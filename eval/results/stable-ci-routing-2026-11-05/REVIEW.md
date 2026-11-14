# Ordinary CI stable-version routing — November 5

Independent release review found that ordinary CI sends an unsigned stable
binary to installer smoke without its mandatory signed bundle. The new test
executes the actual CI step against a disposable stable-version fixture and
fails with the missing-bundle error before repair. CI now explicitly uses
binary-only network isolation for a canonical stable version; alpha CI keeps
full installer coverage. The protected stable workflow still tests actual signed
bundles on both native targets.

All five routing tests pass after repair, including ordinary stable release-smoke
failure propagation, retained alpha installer failure propagation, real signature
verification and signed-bundle/Gatekeeper refusal paths. Actionlint and source
whitespace checks pass. Independent AI review approved the diff and red/green
logs. Stub OS tools validate orchestration, not real Gatekeeper/network isolation.
