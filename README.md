# rsemu/.github

The shared CI and release workflows resolve dependencies from crates.io.
Publish a new dependency version before requiring it in another crate.
For local development against sibling checkouts, use
[rsemu-dev](https://github.com/rsemu/rsemu-dev).

* `.github/workflows/crate-ci.yml` — fmt, clippy (`-D warnings`, all features
  and no default features), tests, the `no_std` gate, wasm targets,
  cross-target checks (macOS, Windows, aarch64), MSRV, the dependency policy
  and rustdoc; the crate's `fuzz/` package, when it has one, built and its
  committed corpora replayed; with `arm64-tests`, the crate's tests on a
  native aarch64 runner; with `wasm-threads-tests`, the crate's threaded
  tests executed on `wasm32-wasip1-threads` under wasmer. Each crate's
  `ci.yml` is a few lines calling it.
* `.github/workflows/release-plz.yml` — release PRs and publication. The
  GitHub operations use `RELEASE_PLZ_TOKEN`. Publication uses the caller's
  `CARGO_REGISTRY_TOKEN` or [trusted publishing](#trusted-publishing).
* `scripts/deps-policy.py` — the dependency policy.
* `scripts/fetch-testdata.sh` — fetches or builds the conformance corpora and
  guest images that env-gated tests read. Run it from the root of the crate
  whose tests use the corpus: it writes that crate's `testdata/`, and a corpus
  that is built compiles its fixture from that crate's tree.
* `scripts/wasi-threads-run.sh` — cargo's runner for `wasm32-wasip1-threads`
  (wasmer), used by the `wasm-threads` job.

## Trusted publishing

All 44 family crates use trusted publishing. Each crate and the standalone
`rsemu` frontend have their own registered publisher. Run
[`./dev.py releases`](https://github.com/rsemu/rsemu-dev#tracking-releases)
in rsemu-dev to see the release PR and CI state for each repository.

For a new crate, publish the first version and have an owner add a GitHub
publisher in its settings on [crates.io](https://crates.io/docs/trusted-publishing).
Use owner `rsemu`, the crate's own repository name, workflow filename
`release-plz.yml` and no environment. crates.io checks the
[calling workflow](https://github.com/rust-lang/crates.io/blob/main/crates/crates_io_trustpub/src/github/claims.rs)
in the [GitHub OIDC token](https://docs.github.com/en/actions/how-tos/secure-your-work/security-harden-deployments/oidc-with-reusable-workflows).

In that repository's `.github/workflows/release-plz.yml`, keep the push
trigger on `master` and replace the job with the following configuration.
Passing only the GitHub secret opts in to trusted publishing.

```yaml
jobs:
  release-plz:
    permissions:
      contents: write
      pull-requests: write
      id-token: write
    uses: rsemu/.github/.github/workflows/release-plz.yml@master
    secrets:
      RELEASE_PLZ_TOKEN: ${{ secrets.RELEASE_PLZ_TOKEN }}
```

The release job inherits those permissions. The release PR job drops
`id-token`. [Release-plz](https://release-plz.dev/docs/github/quickstart)
requests a temporary crates.io token when publishing. If the caller
supplies a registry token, that token takes precedence.

The standalone [rsemu workflow](https://github.com/rsemu/rsemu/blob/master/.github/workflows/release-plz.yml)
uses the same publisher settings with repository `rsemu`. In its
`release-plz-release` job, set `permissions` to the three entries above
and remove the entire `CARGO_REGISTRY_TOKEN` environment entry. Leave the
PR job's permissions unchanged.

Verify the next merged release PR publishes the expected version on
crates.io with the correct workflow attribution. A regular push only
checks the workflow setup. To roll back while crates.io still permits
API tokens, pass `CARGO_REGISTRY_TOKEN` explicitly alongside
`RELEASE_PLZ_TOKEN` and remove `id-token: write`.

MIT.
