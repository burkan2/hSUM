# hSUM release signing keys

| Release | Public key | OpenPGP fingerprint |
|---|---|---|
| v0.5.0 | [December 2026](keys/hsum-2026-12.asc) | `45C8AC496C331A3A2E2A96E8CA600F2613F805B8` |
| v0.1.0-alpha.4 | [July 2026](keys/hsum-2026-07.asc) | `CC347C55B843B385653132F0C963D2D0526C0B5B` |

Starting with v0.5.0, hSUM uses a new signing key. The previous key
could no longer be unlocked to sign the transition. The original tags and
archives remain unchanged.

Compare the full fingerprint against a trusted copy before importing the
key. To verify the v0.5.0 tag from a clone of this repository, run

```sh
gpg --show-keys --fingerprint docs/keys/hsum-2026-12.asc
gpg --import docs/keys/hsum-2026-12.asc
git fetch origin tag v0.5.0
git verify-tag v0.5.0
```

Check the archive separately using the [download verification steps](../README.md#verifying-a-release).
