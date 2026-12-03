# Release checklist

## Before the first commit

- [ ] Use a fresh, clearly named folder; preserve a backup of the working model.
- [ ] Confirm the five application files match `SOURCE_MANIFEST.json`.
- [ ] Install the reviewed dependencies in a separate environment and run the app.
- [ ] `python scripts/check_release.py` passes.
- [ ] Existing 50 tests pass; run `python scripts/run_demo.py` and compare the fixture.
- [ ] Click through Mission, advanced assumptions, diagnostics, Ceres and result details.
- [ ] Understand the default-architecture/legacy limitations of Compare and Visual tools.
- [ ] Do not assert ROI surface/map/market stresses are validated integrated mission tools.
- [ ] Record Python/package versions and distinguish live JPL data from fallbacks.
- [ ] No real key in `.env.example`, source, docs, screenshots, examples or Git history.
- [ ] No `.env`, `.venv`, local secrets, generated results or private workbooks staged.
- [ ] Decide licensing before describing the repository as open source.
- [ ] No invented performance, customer, affiliation, release date, URL or deployment badge.

## Before making public

- [ ] Root README renders, all relative documentation links resolve.
- [ ] Source evidence and current limitations are prominent and understandable.
- [ ] GitHub Actions succeeds on the actual remote runner; inspect any failures.
- [ ] About description says scenario/research model, not proven mining profitability.
- [ ] Optional screenshots contain no private information and label scenario outputs.
- [ ] AI is disabled for a public demo unless usage/cost protections are deliberately addressed.
- [ ] Check deployment separately; public source is not the same as a live application.

## Before tagging a beta

- [ ] Choose the final commit; update citation URL/date and CHANGELOG intentionally.
- [ ] Tag a pre-release such as `v0.1.0-beta.1`, not a production/validated release.
- [ ] Include environment, checks, limitations and documentation in release notes.
- [ ] Any uploaded archive includes hidden public configuration but excludes credentials.
- [ ] Revoke any accidentally exposed key; deleting a file is not revocation.

## Checks are not guarantees

The checker validates source hashes/syntax, local Markdown file targets and a few
credential patterns. It does not prove absence of all secrets, ownership/licensing,
scientific validity, all external URL availability or correctness of all features.
