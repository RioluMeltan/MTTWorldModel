# Cross-platform report verification draft

`report-reproduction.yml` is a proposed GitHub Actions workflow for audit A38. It is
stored here as a draft and does not execute from this directory. Its official action
refs and uv release were checked through the GitHub API when it was prepared.

The workflow installs Python through uv, synchronizes the existing lockfile, runs
the real small-report reproduction and byte-tamper tests on Windows and Linux,
then checks report integrity and module contracts. Its optional `full_report`
input runs `bbx reproduce` against the complete published report on both platforms.
The small test alone does not prove that the full report reproduces across platforms.

The current OAuth token has repository write permission but lacks the `workflow`
scope required to publish workflow files. Once a credential with that scope is
available, place the draft at `.github/workflows/report-reproduction.yml`, push it,
and dispatch it with `full_report=true`. Keep the run URL, commit SHA, and each
platform's result in the owner evidence. A draft, a successful push, or a queued
job is not a passing result.

The connected GitHub integration was also checked: it reports repository push
permission, but creating this workflow through it returned HTTP 403, “Resource
not accessible by integration.” No workflow file was published by that attempt.

The original full local Windows `bbx reproduce` session exited with status 0.
A tool transport/runtime restart lost its final console text; the recovered
terminal status is the evidence retained. The evaluator is no longer running,
`bbx report-check` passes, and the committed report remains byte-identical to Git
with LF line endings. WSL is not installed locally, so no Linux result is claimed.
Independent audit approval remains with seat A; do not modify the signed audit
based on this draft or the owner's verification.
