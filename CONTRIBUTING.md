# Contributing

This is an early research application. Useful contributions include reproducible
calculation bugs, unit tests, source corrections, explicit uncertainty treatment,
and careful integration of existing helper tools with the main Mission settings.

Before suggesting an improvement, read [Known limitations](docs/KNOWN_LIMITATIONS.md).
An unfavorable NPV is not itself a bug, and a published laboratory result does not
justify assigning an industrial-scale throughput or reliability without a model.

For an issue, include the target, resource class, cost scenario, all relevant
controls, spreadsheet basis (without confidential content), Python/package versions,
expected behavior, actual behavior and traceback. Never include credentials.

For a change, separate presentation edits from calculation changes, add a regression
test, document units/provenance and rerun the tests. Do not silently replace an
assumption with a fact or add an empirical-sounding coefficient without evidence.

Licensing is not yet selected. Agree contribution/reuse terms with the project
owner before submitting code for incorporation into a public licensed release.
