# Security policy

## Supported releases

Security fixes target the latest published hSUM release. Supported platforms include macOS arm64 and Linux x86_64 on local filesystems.
Windows and every unlisted platform are unsupported.

## Alpha.4 dependency review

v0.5.0 keeps the same dependency versions. This review still applies.

On 2026-12-16, `cargo deny --locked check advisories` against the published
alpha.4 lockfile and [RustSec snapshot 6ec1da0](https://github.com/RustSec/advisory-db/tree/6ec1da012ca7d3ca50dbd106194d42cbf6d84f3b)
reported nine matches. Six are vulnerability advisories, two concern
unsoundness and one concerns maintenance. A package match alone does not
establish reachability in hSUM. Review is open.

| Locked package | RustSec advisories |
| --- | --- |
| chrono 0.4.45 | [0543](https://rustsec.org/advisories/RUSTSEC-2026-0543.html) |
| libsqlite3-sys 0.37.0 | [0459](https://rustsec.org/advisories/RUSTSEC-2026-0459.html) |
| rmcp 2.2.0 | [0457](https://rustsec.org/advisories/RUSTSEC-2026-0457.html), [0462](https://rustsec.org/advisories/RUSTSEC-2026-0462.html) |
| rustix 1.1.4 | [0486](https://rustsec.org/advisories/RUSTSEC-2026-0486.html) |
| serde_json 1.0.150 | [0649](https://rustsec.org/advisories/RUSTSEC-2026-0649.html), [0650](https://rustsec.org/advisories/RUSTSEC-2026-0650.html), [0659](https://rustsec.org/advisories/RUSTSEC-2026-0659.html) |
| tokio 1.53.0 | [0386](https://rustsec.org/advisories/RUSTSEC-2026-0386.html) |

Keep trials optional and isolated. Avoid sensitive repositories and required CI
integrations pending review. The published macOS build has no Developer ID
signature or notarization. [Release verification](README.md#verifying-a-release)
covers the signed tag, checksums and archive SBOM attestations.

## Report a vulnerability

Use [Report a vulnerability](https://github.com/burkan2/hSUM/security/advisories/new) to
open a private report. Do not file a public issue for a suspected
vulnerability.

Reports should include the affected hSUM version, operating system and
architecture, minimal reproduction steps, expected and actual behaviour, and
whether source files or index data could be disclosed, modified, or made
unavailable. Do not attach private source material unless a maintainer has
provided a secure handling path.

## Response target

Maintainers aim to acknowledge valid reports within three business days and to
provide a status update at least every seven calendar days. Fix timing depends
on impact and reproducibility. We will credit reporters only with their
permission.

## Release compromise

If a release artifact, signing credential, or release workflow is suspected to
be compromised, maintainers will immediately pause new releases, revoke the
affected credentials, mark the affected GitHub Release as compromised, publish
a replacement release with new checksums and provenance, and explain the scope
and remediation in that release's notes.
