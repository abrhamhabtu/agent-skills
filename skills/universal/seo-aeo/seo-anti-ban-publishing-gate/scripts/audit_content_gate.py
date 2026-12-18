#!/usr/bin/env python3
"""SEO Anti-Ban Publishing Gate: pre-publish content audit.

Zero-dependency Python 3 CLI. Audits a directory of Markdown, MDX, or HTML
content files before publishing or launching a site.

Checks (each gate reports PASS, WARN, or FAIL):
  1. Velocity / date clustering (daily and weekly caps, launch-day burst)
  2. AI slop phrase scanner (slop density per 1,000 words)
  3. Near-duplicate / template uniformity (5-gram word shingle Jaccard)
  4. Thin content and heading-skeleton diversity
  5. Uncited numeric or study claims

Exit codes: 0 = PASS or WARN, 1 = at least one FAIL, 2 = usage or input error.

Thresholds are conservative operating heuristics for quality control. They are
not published Google limits. Google has said publishing frequency alone does
not make something spam; the risk is low-value scaled content.
"""

import argparse
import datetime as dt
import html
import json
import os
import re
import sys
from collections import Counter, defaultdict

CONTENT_EXTS = (".md", ".mdx", ".markdown", ".html", ".htm")
SKIP_DIRS = {"node_modules", ".git", ".next", "dist", "build", ".astro", ".cache", "vendor"}

# Daily and weekly publish caps by domain age (defaults; override daily with --max-per-day)
AGE_DEFAULTS = {
    "new": {"per_day": 3, "per_week": 10, "launch_day_cap": 10},
    "growing": {"per_day": 5, "per_week": 20, "launch_day_cap": 15},
    "established": {"per_day": 10, "per_week": 40, "launch_day_cap": 25},
}
LAUNCH_WINDOW_DAYS = 7  # files within 7 days of the earliest date count as "launch window"

# AI slop phrases. "strong" phrases are high-signal tells; "soft" phrases are common filler.
SLOP_STRONG = [
    "in today's fast-paced world",
    "in today's digital age",
    "in today's digital landscape",
    "in the ever-evolving",
    "ever-evolving landscape",
    "let's dive in",
    "dive into",
    "deep dive",
    "it's a game changer",
    "game-changer",
    "game changer",
    "delve into",
    "delve",
    "tapestry",
    "unlock the secrets",
    "unlock the power",
    "navigate the complexities",
    "navigating the",
    "it's important to note",
    "it is important to note",
    "it's worth noting",
    "in conclusion",
    "as an ai language model",
    "as a large language model",
    "i hope this helps",
    "revolutionize",
    "revolutionizing",
    "embark on",
    "a testament to",
    "stands as a testament",
    "nestled",
    "look no further",
]
SLOP_SOFT = [
    "it's not just",
    "not just a",
    "more than just",
    "elevate your",
    "seamless",
    "seamlessly",
    "robust",
    "cutting-edge",
    "leverage",
    "harness the power",
    "comprehensive guide",
    "ultimate guide",
    "when it comes to",
    "in the realm of",
    "landscape",
    "furthermore",
    "moreover",
    "whether you're a",
    "buckle up",
]

CLAIM_PATTERNS = [
    re.compile(r"\b\d+(?:\.\d+)?\s?(?:%|percent\b)", re.I),
    re.compile(r"(?:\$|\u00a3|\u20ac)\s?\d[\d,.]*\s?(?:k|m|bn|billion|million|thousand)?\b", re.I),
    re.compile(r"\b\d[\d,.]*\s?(?:x|times)\s+(?:more|faster|higher|better|less|cheaper)\b", re.I),
    re.compile(
        r"\b(?:studies show|study shows|research shows|research proves|studies prove|"
        r"research suggests|studies suggest|according to (?:a|the|recent) (?:study|report|survey)|"
        r"surveys? (?:show|found)|data shows|statistics show|experts agree)\b",
        re.I,
    ),
]
CITATION_HINTS = re.compile(
    r"(\]\(|<a\s|\bcitationlink\b|\[\^[^\]]+\]|\bsource:|\bsources:|\bcited\b|\bcitation\b|https?://|"
    r"\baccording to [A-Z]|\(\s*[A-Z][A-Za-z.& ]+,\s*(?:19|20)\d\d\s*\))",
)

DATE_KEYS = ("date", "publishedat", "pubdate", "publishdate", "published", "datepublished", "created")


def read_text(path):
    with open(path, "r", encoding="utf-8", errors="replace") as fh:
        return fh.read()


def split_frontmatter(text):
    if text.startswith("---"):
        m = re.match(r"^---\s*\n(.*?)\n---\s*\n?(.*)$", text, re.S)
        if m:
            return m.group(1), m.group(2)
    return "", text


def parse_date_value(value):
    value = value.strip().strip("\"'")
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})", value)
    if m:
        try:
            return dt.date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        except ValueError:
            return None
    return None


def extract_date(path, raw, is_html):
    fm, _ = split_frontmatter(raw)
    for line in fm.splitlines():
        if ":" in line:
            key, val = line.split(":", 1)
            if key.strip().lower().replace("_", "") in DATE_KEYS:
                d = parse_date_value(val)
                if d:
                    return d, "frontmatter"
    if is_html:
        for pat in (
            r'<meta[^>]+(?:property|name)=["\'](?:article:published_time|datePublished|date|pubdate)["\'][^>]+content=["\']([^"\']+)',
            r'"datePublished"\s*:\s*"([^"]+)"',
            r'<time[^>]+datetime=["\']([^"\']+)',
        ):
            m = re.search(pat, raw, re.I)
            if m:
                d = parse_date_value(m.group(1))
                if d:
                    return d, "html-meta"
    try:
        return dt.date.fromtimestamp(os.path.getmtime(path)), "mtime"
    except OSError:
        return None, "none"


def strip_html(text):
    text = re.sub(r"(?is)<(script|style|noscript|svg)[^>]*>.*?</\1>", " ", text)
    text = re.sub(r"(?s)<!--.*?-->", " ", text)
    return html.unescape(re.sub(r"<[^>]+>", " ", text))


def body_text(raw, is_html):
    _, body = split_frontmatter(raw)
    if is_html:
        m = re.search(r"(?is)<(?:article|main)[^>]*>(.*?)</(?:article|main)>", body)
        if m:
            body = m.group(1)
        body = re.sub(r"(?is)<(nav|header|footer|aside)[^>]*>.*?</\1>", " ", body)
        body = re.sub(r"(?i)<a\s", " citationlink <a ", body)  # keep a citation marker for links
        body = re.sub(r"(?i)</(p|li|h[1-6]|div|tr|blockquote|section)>|<br\s*/?>", ". ", body)
        body = strip_html(body)
    body = re.sub(r"(?m)^\s*#{1,6}\s+", ". ", body)  # headings become sentence boundaries
    body = re.sub(r"(?s)\x60\x60\x60.*?\x60\x60\x60", " ", body)
    body = re.sub(r"(?s)\{/\*.*?\*/\}", " ", body)
    body = re.sub(r"(?m)^\s*(?:import|export)\s.*$", " ", body)
    return body


def headings_h2(raw, is_html):
    _, body = split_frontmatter(raw)
    if is_html:
        hs = [strip_html(h) for h in re.findall(r"(?is)<h2[^>]*>(.*?)</h2>", body)]
    else:
        hs = re.findall(r"(?m)^##\s+(.+?)\s*#*\s*$", body)
    return [re.sub(r"\s+", " ", h).strip().lower() for h in hs if h.strip()]


def words(text):
    return re.findall(r"[a-z0-9][a-z0-9'\-]*", text.lower())


def shingles(tokens, k=5):
    if len(tokens) < k:
        return set(tuple(tokens)) if tokens else set()
    return {tuple(tokens[i : i + k]) for i in range(len(tokens) - k + 1)}


def jaccard(a, b):
    if not a or not b:
        return 0.0
    inter = len(a & b)
    return inter / float(len(a) + len(b) - inter)


def find_slop(text):
    low = text.lower().replace("\u2019", "'")
    strong_hits = Counter()
    for phrase in SLOP_STRONG:
        n = low.count(phrase)
        if n:
            strong_hits[phrase] += n
    # collapse overlapping strong phrases (e.g. "delve" inside "delve into")
    strong = sum(strong_hits.values())
    delve_overlap = min(strong_hits.get("delve", 0), strong_hits.get("delve into", 0))
    strong -= delve_overlap
    gc_overlap = min(
        strong_hits.get("game changer", 0),
        strong_hits.get("game-changer", 0) + strong_hits.get("it's a game changer", 0),
    )
    strong -= gc_overlap
    soft_hits = Counter()
    for phrase in SLOP_SOFT:
        n = low.count(phrase)
        if n:
            soft_hits[phrase] += n
    return strong_hits, strong, soft_hits, sum(soft_hits.values())


def split_sentences(text):
    text = re.sub(r"\s+", " ", text)
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"'(])", text) if s.strip()]


def strip_links_keep(s):
    return re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)


def uncited_claims(raw, body, is_html):
    """Return sentences with numeric or study claims that lack a nearby citation.

    A citation is a markdown or HTML link, footnote, URL, "Source:" label, or an
    "(Author, year)" style reference in the same sentence or the next one.
    """
    sents = split_sentences(body)
    _, raw_body = split_frontmatter(raw)
    raw_sents = split_sentences(re.sub(r"(?s)\x60\x60\x60.*?\x60\x60\x60", " ", raw_body))
    flagged = []
    for i, s in enumerate(sents):
        if not any(p.search(s) for p in CLAIM_PATTERNS):
            continue
        window = s + " " + (sents[i + 1] if i + 1 < len(sents) else "")
        cited = bool(CITATION_HINTS.search(window))
        if not cited:
            head = " ".join(words(s)[:4])
            for j, rs in enumerate(raw_sents):
                plain = strip_html(strip_links_keep(rs)) if is_html else strip_links_keep(rs)
                if head and " ".join(words(plain)[:4]) == head:
                    nxt = raw_sents[j + 1] if j + 1 < len(raw_sents) else ""
                    if CITATION_HINTS.search(rs + " " + nxt):
                        cited = True
                    break
        if not cited:
            flagged.append(s[:180])
    return flagged


def collect_files(root):
    out = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS and not d.startswith(".")]
        for fn in filenames:
            if fn.lower().endswith(CONTENT_EXTS):
                out.append(os.path.join(dirpath, fn))
    return sorted(out)


def gate(name, status, details):
    return {"gate": name, "status": status, "details": details}


def worst(statuses):
    if "FAIL" in statuses:
        return "FAIL"
    if "WARN" in statuses:
        return "WARN"
    return "PASS"


def main(argv=None):
    ap = argparse.ArgumentParser(
        description="SEO Anti-Ban Publishing Gate: audit content files before publishing."
    )
    ap.add_argument("--dir", required=True, help="Directory of .md, .mdx, .markdown, .html files")
    ap.add_argument("--domain-age", choices=sorted(AGE_DEFAULTS), default="new")
    ap.add_argument("--max-per-day", type=int, default=None, help="Override daily publish cap")
    ap.add_argument("--min-words", type=int, default=300, help="Thin content threshold (default 300)")
    ap.add_argument("--similarity", type=float, default=0.40, help="5-gram Jaccard FAIL threshold (default 0.40)")
    ap.add_argument("--json", action="store_true", help="Print JSON report")
    args = ap.parse_args(argv)

    if not os.path.isdir(args.dir):
        print("error: --dir is not a directory: %s" % args.dir, file=sys.stderr)
        return 2

    files = collect_files(args.dir)
    if not files:
        print("error: no content files found in %s" % args.dir, file=sys.stderr)
        return 2

    defaults = AGE_DEFAULTS[args.domain_age]
    per_day = args.max_per_day if args.max_per_day is not None else defaults["per_day"]
    per_week = max(defaults["per_week"], per_day)
    launch_cap = max(defaults["launch_day_cap"], per_day)

    docs = []
    for path in files:
        raw = read_text(path)
        is_html = path.lower().endswith((".html", ".htm"))
        body = body_text(raw, is_html)
        toks = words(body)
        date, date_src = extract_date(path, raw, is_html)
        docs.append(
            {
                "path": os.path.relpath(path, args.dir),
                "raw": raw,
                "body": body,
                "tokens": toks,
                "words": len(toks),
                "h2": headings_h2(raw, is_html),
                "date": date,
                "date_src": date_src,
                "is_html": is_html,
            }
        )

    gates = []

    # ---- Gate 1: velocity / date clustering
    by_day = defaultdict(list)
    for d in docs:
        if d["date"]:
            by_day[d["date"]].append(d["path"])
    v_status = []
    v_details = []
    days = sorted(by_day)
    if days:
        earliest = days[0]
        for day in days:
            n = len(by_day[day])
            in_launch = (day - earliest).days < LAUNCH_WINDOW_DAYS
            if n > launch_cap or (args.domain_age == "new" and in_launch and n > 10):
                v_status.append("FAIL")
                v_details.append(
                    "%s: %d files published (burst above cap %d for %s domain%s): %s"
                    % (
                        day,
                        n,
                        launch_cap,
                        args.domain_age,
                        ", launch window" if in_launch else "",
                        ", ".join(by_day[day][:12]),
                    )
                )
            elif n > per_day:
                v_status.append("WARN")
                v_details.append("%s: %d files published, above daily cap %d" % (day, n, per_day))
        for i, start in enumerate(days):
            end = start + dt.timedelta(days=6)
            n = sum(len(by_day[x]) for x in days[i:] if x <= end)
            if n > per_week * 2:
                v_status.append("FAIL")
                v_details.append("week starting %s: %d files, above 2x weekly cap %d" % (start, n, per_week))
                break
            if n > per_week:
                v_status.append("WARN")
                v_details.append("week starting %s: %d files, above weekly cap %d" % (start, n, per_week))
                break
        mtime_used = [d["path"] for d in docs if d["date_src"] == "mtime"]
        if mtime_used:
            v_details.append(
                "note: %d file(s) had no date/publishedAt/pubDate; file mtime used: %s"
                % (len(mtime_used), ", ".join(mtime_used[:8]))
            )
    v_details.insert(
        0,
        "domain-age=%s, daily cap=%d, weekly cap=%d, burst FAIL above=%d"
        % (args.domain_age, per_day, per_week, launch_cap),
    )
    gates.append(gate("1. Publishing velocity", worst(v_status), v_details))

    # ---- Gate 2: AI slop
    s_status = []
    s_details = []
    total_words = sum(d["words"] for d in docs) or 1
    total_strong = 0
    total_soft = 0
    for d in docs:
        hits, strong, soft_hits, soft = find_slop(d["body"])
        total_strong += strong
        total_soft += soft
        density = (strong + 0.5 * soft) * 1000.0 / max(d["words"], 1)
        d["slop_density"] = round(density, 2)
        top = ", ".join("%s x%d" % kv for kv in (hits + soft_hits).most_common(5))
        if strong >= 3 or density >= 6.0:
            s_status.append("FAIL")
            s_details.append("FAIL %s: %d strong slop hits, density %.1f/1k words [%s]" % (d["path"], strong, density, top))
        elif strong >= 1 or density >= 3.0:
            s_status.append("WARN")
            s_details.append("WARN %s: %d strong slop hits, density %.1f/1k words [%s]" % (d["path"], strong, density, top))
    site_density = (total_strong + 0.5 * total_soft) * 1000.0 / total_words
    if site_density >= 6.0:
        s_status.append("FAIL")
    elif site_density >= 3.0:
        s_status.append("WARN")
    s_details.insert(
        0,
        "site slop density %.2f per 1k words (strong hits %d, soft hits %d)" % (site_density, total_strong, total_soft),
    )
    gates.append(gate("2. AI slop phrases", worst(s_status), s_details))

    # ---- Gate 3: near duplicates
    n_status = []
    n_details = []
    sh = [shingles(d["tokens"]) for d in docs]
    pairs = []
    for i in range(len(docs)):
        for j in range(i + 1, len(docs)):
            sim = jaccard(sh[i], sh[j])
            if sim >= 0.25:
                pairs.append((sim, docs[i]["path"], docs[j]["path"]))
    pairs.sort(reverse=True)
    for sim, a, b in pairs[:25]:
        if sim >= args.similarity:
            n_status.append("FAIL")
            n_details.append("FAIL %.0f%% similar: %s <-> %s" % (sim * 100, a, b))
        else:
            n_status.append("WARN")
            n_details.append("WARN %.0f%% similar: %s <-> %s" % (sim * 100, a, b))
    n_details.insert(
        0, "%d pair(s) at or above 25%% 5-gram similarity; FAIL threshold %.0f%%" % (len(pairs), args.similarity * 100)
    )
    gates.append(gate("3. Near-duplicate / template uniformity", worst(n_status), n_details))

    # ---- Gate 4: thin content and heading diversity
    t_status = []
    t_details = []
    for d in docs:
        if d["words"] < args.min_words / 2.0:
            t_status.append("FAIL")
            t_details.append("FAIL thin: %s (%d words, under %d)" % (d["path"], d["words"], args.min_words / 2))
        elif d["words"] < args.min_words:
            t_status.append("WARN")
            t_details.append("WARN short: %s (%d words, under %d)" % (d["path"], d["words"], args.min_words))
    skeletons = defaultdict(list)
    for d in docs:
        if len(d["h2"]) >= 2:
            skeletons[tuple(d["h2"])].append(d["path"])
    with_h2 = sum(1 for d in docs if len(d["h2"]) >= 2)
    for skel, paths in skeletons.items():
        if len(paths) >= 3:
            share = len(paths) / float(max(with_h2, 1))
            st = "FAIL" if (len(paths) >= 4 or share >= 0.5) else "WARN"
            t_status.append(st)
            t_details.append(
                "%s identical H2 skeleton on %d files (%s): %s"
                % (st, len(paths), " > ".join(skel[:6]), ", ".join(paths[:10]))
            )
    t_details.insert(0, "%d file(s), %d with 2+ H2 headings; thin threshold %d words" % (len(docs), with_h2, args.min_words))
    gates.append(gate("4. Thin content / heading diversity", worst(t_status), t_details))

    # ---- Gate 5: uncited claims
    c_status = []
    c_details = []
    total_claims = 0
    for d in docs:
        flagged = uncited_claims(d["raw"], d["body"], d["is_html"])
        if flagged:
            total_claims += len(flagged)
            st = "FAIL" if len(flagged) >= 3 else "WARN"
            c_status.append(st)
            c_details.append("%s %s: %d uncited numeric/study claim(s)" % (st, d["path"], len(flagged)))
            for f in flagged[:4]:
                c_details.append("    - %s" % f)
    c_details.insert(
        0, "%d uncited claim(s) found (percentages, money amounts, multipliers, 'studies show')" % total_claims
    )
    gates.append(gate("5. Uncited numeric / study claims", worst(c_status), c_details))

    overall = worst([g["status"] for g in gates])
    exit_code = 1 if overall == "FAIL" else 0

    if args.json:
        print(
            json.dumps(
                {
                    "dir": args.dir,
                    "files": len(docs),
                    "domain_age": args.domain_age,
                    "overall": overall,
                    "gates": gates,
                    "files_detail": [
                        {
                            "path": d["path"],
                            "words": d["words"],
                            "date": d["date"].isoformat() if d["date"] else None,
                            "date_source": d["date_src"],
                            "slop_density_per_1k": d.get("slop_density"),
                        }
                        for d in docs
                    ],
                },
                indent=2,
            )
        )
    else:
        print("SEO Anti-Ban Publishing Gate")
        print("Directory: %s   Files: %d   Domain age: %s" % (args.dir, len(docs), args.domain_age))
        print("-" * 72)
        for g in gates:
            print("[%s] %s" % (g["status"], g["gate"]))
            for line in g["details"]:
                print("    " + line)
        print("-" * 72)
        print("OVERALL: %s (exit %d)" % (overall, exit_code))
        if overall == "FAIL":
            print("Do not publish or launch until every FAIL is fixed.")
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
