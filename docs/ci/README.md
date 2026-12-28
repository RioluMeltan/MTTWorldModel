# Cross-platform report verification

The [GitHub Actions workflow](../../.github/workflows/report-reproduction.yml)
runs on Ubuntu and Windows whenever a push to main changes the published report.
Each job installs Python and the locked dependencies, tests real regeneration
and byte tampering, checks the Brief against the report and verifies contracts.
It then runs the full byte comparison with **uv run bbx reproduce**.

To repeat the check, open **Actions → Report reproduction across platforms →
Run workflow** on main. Select **full_report** to include the full comparison.
A run without this option checks only the small example and report integrity.

Record the commit, run link and both job outcomes for A38. A queued job,
a small run or a single platform does not establish cross-platform equality.
The auditor owns the independent assessment.
