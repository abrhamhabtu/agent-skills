---
name: universal-pqc-audit
description: Audit a repository for post-quantum cryptography readiness. Use when inventorying TLS, SSH, IPsec, certificates, code signing, or identity credentials, flagging weak algorithms, or writing a PQC migration plan. Triggers on pqc, post-quantum, quantum-safe, ML-KEM, ML-DSA, TLS 1.3, or crypto inventory tasks.
triggers:
  - pqc
  - post-quantum
  - post quantum
  - quantum-safe
  - quantum resistant
  - ML-KEM
  - ML-DSA
  - SLH-DSA
  - TLS 1.3
  - hybrid key exchange
  - crypto inventory
  - cryptography audit
agent: universal
---

# Post-Quantum Cryptography Audit

Guide an agent through a repository audit that follows the six post-quantum cryptography (PQC) actions summarized in the [Grok Build post-quantum migration announcement](https://grok.com/news/post-quantum-migration-with-grok-build). The deliverable is a prioritized migration plan. Code changes and pull requests come later, and only when the user asks for them.

## When to Use

- The user asks for a PQC, post-quantum, or quantum-safe audit of a repo
- The user wants a crypto inventory covering TLS, IPsec, SSH, certificates, code signing, or identity credentials
- The user wants weak algorithms flagged and a migration plan, not a vague security review
- A later PR might weaken TLS, SSH, or IPsec, drop hybrid key exchange, or add classical-only crypto on a sensitive path

Do not use this skill for a general app-security review (injection, XSS, authz). Use a hardening skill for that. This skill is about cryptographic algorithms and where they run.

## Rules

1. **Read first.** Inventory and write the plan before proposing any patch.
2. **Never commit, push, or open a pull request** unless the user explicitly asks for that action on this work.
3. **Propose fixes as small, reviewable PRs only when asked.** One concern per PR when practical (for example TLS config, then dependency bumps, then signing).
4. **Never print, copy, or commit private keys or other secrets.** If a private key is in the repo, record the path as a finding and stop there. Do not paste key material into the plan or the chat.
5. **Do not invent library support, provider settings, statistics, or citations.** If you name an algorithm, package version, or platform control, you must have seen it in the repo, in upstream docs, or in a live check you actually ran.
6. **Managed hosts that terminate TLS** (including Netlify, Vercel, Cloudflare Pages, GitHub Pages, and many load balancers) are recorded and verified, not edited in this repo, unless the provider documents a repo-level setting that clearly applies.
7. **Do not leave non-PQC defaults in place** when an upgrade path exists. Call out every remaining classical-only default.

## The Six Actions

Work through all six. The plan maps every finding to an action number.

| # | Action | What "done" looks like |
|---|--------|------------------------|
| 1 | Inventory cryptography | Every TLS, IPsec, SSH, certificate, code-signing, and identity-credential use is listed with its algorithms |
| 2 | Move TLS to 1.3 with PQC or hybrid key exchange | TLS 1.3 is required where the stack speaks TLS; weaker protocol fallbacks are removed; hybrid or PQC key exchange (for example `X25519MLKEM768`) is enabled where available |
| 3 | Stand up PQC certificate authorities and roots of trust | A PQC-capable CA or root is in use, or the provider that runs them is identified and its status is recorded |
| 4 | Reissue certificates and re-sign artifacts | Certificates, software, firmware, and update packages are re-signed with approved algorithms |
| 5 | Update dependencies and remove non-PQC defaults | Libraries and products can do PQC, and classical-only defaults are gone |
| 6 | Triage what cannot be upgraded yet | Each blocked system has a written mitigation plan |

## Approved Algorithms (for recommendations)

When you recommend a replacement, use these names. Confirm parameter-set support in the library or CA you are targeting before you prescribe one.

| Purpose | Standard | Names to use |
|---------|----------|--------------|
| Key encapsulation | NIST FIPS 203, *Module-Lattice-Based Key-Encapsulation Mechanism Standard* | ML-KEM, with parameter sets ML-KEM-512, ML-KEM-768, ML-KEM-1024 |
| Digital signatures | NIST FIPS 204, *Module-Lattice-Based Digital Signature Standard* | ML-DSA, with parameter sets ML-DSA-44, ML-DSA-65, ML-DSA-87 |
| Stateless hash-based signatures | NIST FIPS 205, *Stateless Hash-Based Digital Signature Standard* | SLH-DSA, with SHA2 and SHAKE parameter sets such as SLH-DSA-SHA2-128s and SLH-DSA-SHAKE-256f |
| Stateful hash-based signatures (often software or firmware signing) | NIST SP 800-208 | LMS and XMSS, where a stateful scheme is appropriate and state handling is safe |

Hybrid TLS key exchange that combines a classical agreement with ML-KEM (for example `X25519MLKEM768`) counts as progress on Action 2. Do not flag the X25519 half of that hybrid as a standalone weak curve.

Classical algorithms still appear in inventories. Recommend upgrades rather than deleting every classical primitive on sight. Symmetric algorithms such as AES-256 and SHA-384 are outside the weak-algorithm list below unless you find a clearly broken construction (MD5, SHA-1 as a signature hash, DES, 3DES, RC4).

## Auto-Flag Weak Algorithms

During Action 1, mark each of the following as a finding. These are the weak classes called out in the advisory summary.

| Class | Flag when you see | Notes |
|-------|-------------------|-------|
| RSA under 3072 bits | `rsa:2048`, 1024-bit or 2048-bit RSA keys, `openssl genrsa 2048`, JWT or TLS certs whose RSA modulus is < 3072 bits | JWT names such as `RS256` do not encode key size. Inspect the key or certificate. |
| Elliptic curves other than P-384 or P-521 | P-256 / `prime256v1` / `secp256r1`, `secp256k1`, P-224, P-192, standalone X25519 or X448, brainpool curves, `elliptic.P256`, `ES256` | P-384 (`secp384r1`) and P-521 (`secp521r1`) are not auto-flagged by this rule. Standalone X25519 is flagged; `X25519MLKEM768` is not. |
| EdDSA | `Ed25519`, `Ed448`, `EdDSA`, `ssh-ed25519`, `ed25519.GenerateKey` | Record the surface (SSH host key, JWT, Git signing, and so on). |
| Deprecated Diffie-Hellman groups | `diffie-hellman-group1-sha1`, `diffie-hellman-group14-sha1`, `diffie-hellman-group-exchange-sha1`, MODP 768 / 1024 / 1536, custom small DH primes, finite-field DH under 3072 bits | If a config names a DH group and you cannot determine its size, list it as needs-review, not as confirmed-weak. |

Also record, even though they are not in that four-class list:

- TLS 1.0, TLS 1.1, SSL 3, and any explicit fallback that allows them (Action 2)
- TLS 1.2-only endpoints when TLS 1.3 is available in the stack (Action 2)
- Classical-only key exchange or signatures where a PQC or hybrid option exists (Actions 2, 4, 5)

## Steps

### 1. Confirm scope and constraints

- Identify the repo root, languages, package managers, and deploy targets (Vercel, Netlify, AWS, nginx on a VM, and so on).
- Agree the output path for the plan if the user wants a file. Otherwise keep the plan in the reply.
- Do not start editing files.

### 2. Action 1: Inventory cryptography

Search the tree with the patterns in [Search Patterns](#search-patterns). For each hit, record:

- Location as `file:line` (or a config path plus a key name when there is no line, such as a certificate file)
- Surface: TLS, IPsec, SSH, certificate, code signing, or identity credential (JWT, session keys, API client certs, OIDC, and similar)
- Algorithm and, when you can determine it, key size or curve
- Whether it is first-party code, generated config, a vendored dependency, a test fixture, or a managed-provider setting

Inspect public certificates with `openssl x509 -in <cert> -noout -text` and public SSH keys with `ssh-keygen -l -f <key.pub>`. Never run those against a private key in a way that prints the key.

If live hostnames are clearly in scope (production or staging URLs in the repo), you may observe the current TLS handshake, for example:

```bash
openssl s_client -tls1_3 -connect HOST:443 </dev/null 2>/dev/null | openssl x509 -noout -text
openssl s_client -tls1_3 -groups X25519MLKEM768 -connect HOST:443 </dev/null
```

Treat handshake output as observed provider or server state. It is not a license to change DNS or edge settings.

### 3. Action 2: TLS 1.3 and hybrid key exchange

For every TLS speaker you own or configure in-repo (Node `https` / `tls` servers, Go `tls.Config`, Python `ssl`, nginx, Caddy, Apache, Envoy, OpenSSL config, load-balancer IaC):

- Require TLS 1.3 when the runtime can do it.
- Remove weaker protocol fallbacks (SSL 3, TLS 1.0, TLS 1.1; drop TLS 1.2 once clients and the platform allow).
- Enable post-quantum or hybrid key exchange where the stack documents it (for example `X25519MLKEM768`). Confirm the exact group or curve name from current docs.
- For managed edge TLS, skip to [Managed TLS Providers](#managed-tls-providers). Record what you verified. Do not invent a config key.

### 4. Action 3: Certificate authorities and roots of trust

- List who issues and who pins certificates: in-repo CAs, private PKI, Let's Encrypt, AWS ACM, Google Trust Services, Cloudflare, the host platform, or a vendor appliance.
- Note any pinned roots, mutual-TLS bundles, or mobile / device trust stores in the repo.
- Recommend standing up or switching to a PQC-capable CA only when that is in the user's control. Otherwise name the provider and the follow-up (ask the provider, watch their PQC root rollout, or plan a pin update).

### 5. Action 4: Reissue and re-sign

- Certificates in use with flagged algorithms should be reissued with approved signature and key-establishment algorithms once the CA can do so.
- Software, firmware, container images, package registries, and auto-update manifests should be re-signed with ML-DSA, SLH-DSA, or (where a stateful scheme is justified) LMS / XMSS.
- Keep the current classical signature in parallel only as a documented transition step, and say how it will be retired.

### 6. Action 5: Dependencies and defaults

- Check manifest and lockfiles (`package.json`, `package-lock.json`, `yarn.lock`, `pnpm-lock.yaml`, `go.mod`, `go.sum`, `Cargo.toml`, `Cargo.lock`, `requirements.txt`, `pyproject.toml`, `Pipfile.lock`, `Gemfile.lock`, `composer.lock`, and language equivalents).
- Find crypto libraries in use (`jsonwebtoken`, `jose`, `node-forge`, `cryptography`, `PyJWT`, `golang.org/x/crypto`, `cloudflare/circl`, `rustls`, `openssl`, and similar).
- Look up, from current upstream docs, whether a newer version enables ML-KEM, ML-DSA, SLH-DSA, or hybrid TLS. Record the current pinned version and the target only if you verified it.
- Flag defaults that still pick a classical algorithm when PQC exists (JWT `algorithm` defaults, TLS curve lists, SSH `HostKeyAlgorithms` / `KexAlgorithms`, OpenSSL provider order). Action 5 is not finished until those defaults change or are explicitly overridden.

### 7. Action 6: Triage blocked systems

For anything that cannot move yet (old clients, a vendor with no PQC, a hardware token, a CA that cannot issue, a runtime too old for TLS 1.3):

- Say why it is blocked
- State the risk of leaving it classical (including that recorded ciphertext may be decrypted later)
- Give a mitigation (network isolation, shorter cert lifetime, extra monitoring, feature freeze on that path, compensating auth)
- Name an owner or review date if the user has that context; otherwise leave owner blank and say so

### 8. Write the migration plan

Fill in the [Migration Plan Template](#migration-plan-template) completely. Sort findings so High and Action 2 / 5 defaults come first, then signing and CA work, then blocked systems.

### 9. Propose code changes only when asked

If the user asks for fixes, implement the smallest in-repo changes that the plan already recommended. Do not touch managed-provider TLS unless they asked and a documented setting exists. Do not commit, push, or open a PR until they say to.

## Search Patterns

Run from the repo root. Adjust globs for the languages that are present. Skip bulky generated trees so first-party hits stay visible.

```bash
EXCLUDES=(
  -g '!**/node_modules/**'
  -g '!**/.git/**'
  -g '!**/dist/**'
  -g '!**/build/**'
  -g '!**/vendor/**'
  -g '!**/.next/**'
  -g '!**/coverage/**'
  -g '!**/__pycache__/**'
  -g '!**/target/**'
)
```

### Node.js `crypto`, Web Crypto, and common wrappers

```bash
rg -n -S "${EXCLUDES[@]}" -g '*.{js,ts,jsx,tsx,mjs,cjs,cts,mts}' \
  'node:crypto|require\(.crypto|from .crypto|webcrypto|crypto\.subtle'

rg -n -S "${EXCLUDES[@]}" -g '*.{js,ts,jsx,tsx,mjs,cjs,cts,mts}' \
  'generateKeyPair(Sync)?|createSign|createVerify|createDiffieHellman|createECDH|diffieHellman|publicEncrypt|privateDecrypt|createCipheriv|createDecipheriv|createHmac|createHash'
```

### JOSE and `jsonwebtoken` algorithm names

```bash
rg -n -S "${EXCLUDES[@]}" -g '*.{js,ts,jsx,tsx,mjs,cjs,cts,mts,json}' \
  'jsonwebtoken|from .jose|require\(.jose|SignJWT|jwt\.(sign|verify|decode)|algorithms?\s*:'

rg -n -S "${EXCLUDES[@]}" \
  '(HS256|HS384|HS512|RS256|RS384|RS512|PS256|PS384|PS512|ES256|ES384|ES512|ES256K|EdDSA)'
```

### TLS and HTTPS server configuration

```bash
rg -n -S "${EXCLUDES[@]}" \
  'minVersion|maxVersion|secureProtocol|honorCipherOrder|TLSv1(\.[0-3])?|SSLv3|ssl_protocols|ssl_ciphers|ssl_ecdh_curve|SSLProtocol|SSLCipherSuite|MinProtocol|CipherString|tls\.Config|tls\.VersionTLS|CurvePreferences|CipherSuites|ssl\.(PROTOCOL_|TLSVersion|create_default_context)|OP_NO_TLSv|X25519MLKEM768|X25519|secp256r1|prime256v1|secp384r1|secp521r1'
```

### OpenSSL commands and checked-in keys or certs

```bash
rg -n -S "${EXCLUDES[@]}" \
  'openssl[[:space:]]+(genrsa|req|ecparam|dhparam|gendsa|x509|cms|smime|pkeyutl)|-newkey[[:space:]]+rsa:|-pkeyopt|-algorithm[[:space:]]+(RSA|EC|ED25519|ED448)'

rg -n -S "${EXCLUDES[@]}" \
  'BEGIN (RSA |EC |DSA |OPENSSH |ENCRYPTED )?PRIVATE KEY|BEGIN CERTIFICATE|BEGIN PUBLIC KEY|BEGIN OPENSSH PRIVATE KEY'

# Public material only, after you have the path:
# openssl x509 -in path.crt -noout -text
# ssh-keygen -l -f path.pub
```

### SSH keys and daemon or client config

```bash
rg -n -S "${EXCLUDES[@]}" -g '*ssh*' -g '*.conf' -g '*.config' -g '*.yml' -g '*.yaml' \
  'HostKeyAlgorithms|KexAlgorithms|Ciphers|MACs|PubkeyAcceptedAlgorithms|ssh-rsa|ssh-dss|ssh-ed25519|ecdsa-sha2-nistp256|ecdsa-sha2-nistp384|ecdsa-sha2-nistp521|diffie-hellman-group'

rg -l "${EXCLUDES[@]}" -g 'id_rsa*' -g 'id_dsa*' -g 'id_ecdsa*' -g 'id_ed25519*' -g '*authorized_keys*' -g '*known_hosts*' .
```

### Go and Python libraries

```bash
rg -n -S "${EXCLUDES[@]}" -g '*.go' \
  'crypto/(rsa|tls|x509|ecdsa|ed25519|dsa|elliptic)|golang.org/x/crypto|filippo.io/|cloudflare/circl|rsa\.GenerateKey|ecdsa\.GenerateKey|ed25519\.GenerateKey|elliptic\.P256|elliptic\.P384|elliptic\.P521'

rg -n -S "${EXCLUDES[@]}" -g '*.py' \
  'from cryptography|import cryptography|Crypto\.(PublicKey|Cipher|Signature)|from nacl|import nacl|import jwt|from jose|PyJWT|paramiko|pyOpenSSL|ssl\.|hashlib|ecdsa'
```

### IPsec, signing, and identity

```bash
rg -n -S "${EXCLUDES[@]}" \
  'ikev[12]|strongswan|libreswan|ipsec\.conf|dh-group|modp(1024|1536|2048|3072|4096)|transformset|phase1|phase2'

rg -n -S "${EXCLUDES[@]}" \
  'signtool|codesign|cosign|jarsigner|minisign|gpg[[:space:]]+--sign|authenticode|npm[[:space:]]+publish'

rg -n -S "${EXCLUDES[@]}" \
  'BEGIN (CERTIFICATE REQUEST|TRUSTED CERTIFICATE)|client.?cert|mutual.?tls|mTLS|x509|OIDC|jwks|private_key_jwt'
```

### Lockfiles and manifests

```bash
rg -n -S -g 'package.json' -g 'package-lock.json' -g 'yarn.lock' -g 'pnpm-lock.yaml' \
  'jsonwebtoken|"jose"|node-forge|crypto-js|jsrsasign|elliptic|tweetnacl|libsodium|@noble/curves|@noble/post-quantum'

rg -n -S -g 'go.mod' -g 'go.sum' 'golang.org/x/crypto|filippo.io/|cloudflare/circl'

rg -n -S -g 'requirements*.txt' -g 'pyproject.toml' -g 'Pipfile*' -g 'poetry.lock' \
  'cryptography|pyjwt|python-jose|pynacl|paramiko|pyopenssl|pqcrypto|oqs'

rg -n -S -g 'Cargo.toml' -g 'Cargo.lock' \
  '^(openssl|ring|rustls|p256|p384|ed25519|pqcrypto|oqs|libcrux|aws-lc)'
```

Label hits inside lockfiles or `vendor/` as dependency inventory, not as first-party code to patch in place.

## Managed TLS Providers

If you find `vercel.json`, `.vercel/`, `netlify.toml`, `_redirects`, Cloudflare Pages or Wrangler deploy config, GitHub Pages settings, AWS ACM / CloudFront / ALB Terraform, or similar:

1. Record the provider and the hostname or service.
2. Verify what you can: provider docs, dashboard settings the user can open, or an outbound TLS probe to that hostname.
3. Write the observed TLS version, certificate issuer, key type, and key-exchange groups into the plan.
4. Do not add fake config to "turn on PQC" on that host. If the provider documents a real setting (a terraform argument, a wrangler field, a support flag), cite that document and wait for the user before changing it.
5. Still audit application-level crypto in the same repo (JWT signing, SSH to servers, webhook signatures, in-process TLS clients). Edge termination does not cover those.

## Migration Plan Template

Copy this structure and fill every section. Use `N/A` with a one-line reason rather than deleting a section.

```markdown
# Post-Quantum Migration Plan

- **Repo:**
- **Date:**
- **Scope:**
- **Sources:** Repository search, plus any live TLS checks or provider docs you actually used.

## Summary

| Action | Status (not started / in progress / blocked / done) | Notes |
|--------|------------------------------------------------------|-------|
| 1. Inventory | | |
| 2. TLS 1.3 and hybrid or PQC key exchange | | |
| 3. PQC CAs and roots of trust | | |
| 4. Reissue certificates and re-sign artifacts | | |
| 5. Update dependencies and remove non-PQC defaults | | |
| 6. Triage of blocked systems | | |

## Findings

| ID | Location (`file:line`) | Surface | Algorithm | Risk | Action # | Recommended fix |
|----|------------------------|---------|-----------|------|----------|-----------------|
| F-1 | | TLS / IPsec / SSH / certificate / code signing / identity | | High / Medium / Low / Info | 1-6 | |

Risk guide:

- **High:** Flagged weak algorithm on a live network, identity, or signing path
- **Medium:** Classical-only crypto where a PQC or hybrid option already exists in the stack
- **Low:** Dev-only, docs, or tests that still teach a weak default
- **Info:** Inventory item that is acceptable for now (for example P-384, or hybrid key exchange already enabled)

## Managed TLS and providers

| Provider | Hostname or service | What was verified | PQC status | Follow-up |
|----------|---------------------|-------------------|------------|-----------|
| | | | Unknown / classical / hybrid / PQC | |

## Dependency changes

| Ecosystem | Package | Current version | Target or finding | Notes |
|-----------|---------|-----------------|-------------------|-------|
| | | | | |

## Blocked systems (Action 6)

| System | Why it cannot move yet | Risk if left classical | Mitigation until upgrade | Owner or next review |
|--------|------------------------|------------------------|--------------------------|----------------------|
| | | | | |

## Proposed follow-up PRs

List suggested PR titles and file scope here. Do not open them unless the user asks.

1.
2.
```

## Pitfalls

- Opening a PR, committing, or pushing because the audit "found something obvious"
- Treating `X25519MLKEM768` (or another documented hybrid) as a weak-curve hit
- Flagging every use of SHA-256 or SHA-384; those hashes are still used inside approved schemes
- Assuming `RS256` or `ES256` key size or curve without inspecting the key or certificate
- Dumping private keys, `.p12` / `.pfx` passwords, or raw `authorized_keys` secrets into the plan
- Editing Vercel, Netlify, or other edge TLS from application code that does not control it
- Leaving a classical default in a library you just upgraded (Action 5 is then incomplete)
- Prescribing ML-KEM, ML-DSA, or SLH-DSA in a library whose current docs do not support it
- "Fixing" vendored or third-party code instead of planning an upstream upgrade
- Skipping Action 6 and calling a vendor-blocked path done

## Examples

A TLS fallback in a Node server:

| ID | Location | Surface | Algorithm | Risk | Action # | Recommended fix |
|----|----------|---------|-----------|------|----------|-----------------|
| F-1 | `server/https.ts:42` | TLS | `minVersion: 'TLSv1.2'` with no hybrid group list | Medium | 2 | Require TLS 1.3 and enable a documented hybrid group such as `X25519MLKEM768` if the runtime supports it; remove the 1.2 fallback when clients allow |

A checked-in signing key size:

| ID | Location | Surface | Algorithm | Risk | Action # | Recommended fix |
|----|----------|---------|-----------|------|----------|-----------------|
| F-2 | `scripts/release.sh:18` | Code signing | `openssl genrsa 2048` | High | 1, 4 | Stop generating 2048-bit RSA; plan re-signing with ML-DSA or SLH-DSA once the signing toolchain supports it, and rotate the existing key |
