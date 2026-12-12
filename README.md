# rsemu/.github

Shared CI for the rsemu crates (docs/split/design.md §5, B0 in
[rsemu](https://github.com/rsemu/rsemu)):

* `.github/workflows/crate-ci.yml` — fmt, clippy (`-D warnings`, all features
  and no default features), tests, the `no_std` gate, wasm targets,
  cross-target checks (macOS, Windows, aarch64), MSRV, the dependency policy
  and rustdoc; the crate's `fuzz/` package, when it has one, built and its
  committed corpora replayed; with `arm64-tests`, the crate's tests on a
  native aarch64 runner. Each crate's `ci.yml` is a few lines calling it.
* `.github/workflows/release-plz.yml` — release PRs and publication, with the
  organization's `RELEASE_PLZ_TOKEN` and `CARGO_REGISTRY_TOKEN`.
* `.github/actions/patch` — until a crate's rsemu dependencies are on
  crates.io, writes a `[patch.crates-io]` pointing the unpublished ones at
  their git repositories (rsemu-dev's `gen-patch.py`). It does nothing once
  they are all published.
* `scripts/deps-policy.py` — the dependency policy.

MIT.
