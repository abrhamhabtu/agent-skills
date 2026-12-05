# Post-Quantum Cryptography Audit

Use when inventorying cryptography or planning a post-quantum migration.

## Rules

1. Inventory first; write the six-action plan before any patch
2. Auto-flag RSA under 3072 bits, curves other than P-384 or P-521, EdDSA, and deprecated DH groups
3. Require TLS 1.3 with hybrid or PQC key exchange (for example `X25519MLKEM768`) where available, and remove weaker fallbacks
4. Identify who runs CAs and roots of trust; reissue and re-sign with ML-KEM, ML-DSA, SLH-DSA, or LMS / XMSS as relevant
5. Update dependencies and do not leave non-PQC defaults in place
6. Triage blocked systems with a mitigation plan for each
7. Record and verify managed TLS (Netlify, Vercel, and similar); do not edit provider termination unless a documented setting exists
8. Never commit, push, or open a PR unless the user explicitly asks
9. Never print or commit private keys

## Anti-Patterns

- Treating hybrid key exchange as a weak curve
- Inventing provider settings or library support
- Opening PRs without being asked
- Skipping Action 6 on systems that cannot move yet
- Leaving classical defaults after a dependency bump
