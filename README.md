# rsemu/.github

Shared CI for the rsemu crates (docs/split/design.md §5, B0 in
[rsemu](https://github.com/rsemu/rsemu)):

* `.github/workflows/crate-ci.yml` — fmt, clippy (`-D warnings`, all features
  and no default features), tests, the `no_std` gate, wasm targets,
  cross-target checks (macOS, Windows, aarch64), MSRV, the dependency policy
  and rustdoc; the crate's `fuzz/` package, when it has one, built and its
  committed corpora replayed; with `arm64-tests`, the crate's tests on a
  native aarch64 runner; with `wasm-threads-tests`, the crate's threaded
  tests executed on `wasm32-wasip1-threads` under wasmer. Each crate's
  `ci.yml` is a few lines calling it.
* `.github/workflows/release-plz.yml` — release PRs and publication, with the
  organization's `RELEASE_PLZ_TOKEN` and `CARGO_REGISTRY_TOKEN`.
* `.github/actions/patch` — until a crate's rsemu dependencies are on
  crates.io, writes a `[patch.crates-io]` pointing the unpublished ones at
  their git repositories (rsemu-dev's `gen-patch.py`). It does nothing once
  they are all published.
* `scripts/deps-policy.py` — the dependency policy.
* `scripts/fetch-testdata.sh` — fetches or builds the conformance corpora and
  guest images that env-gated tests read. Run it from the root of the crate
  whose tests use the corpus: it writes that crate's `testdata/`, and a corpus
  that is built compiles its fixture from that crate's tree.
* `scripts/wasi-threads-run.sh` — cargo's runner for `wasm32-wasip1-threads`
  (wasmer), used by the `wasm-threads` job.

MIT.
