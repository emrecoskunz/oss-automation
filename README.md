# OSS automation

[![Public OSS monitor](https://github.com/emrecoskunz/oss-automation/actions/workflows/monitor.yml/badge.svg)](https://github.com/emrecoskunz/oss-automation/actions/workflows/monitor.yml)

## Work queue

[Reports](https://github.com/emrecoskunz/oss-automation/actions/workflows/monitor.yml) · [Open contributions by emrecoskunz](https://github.com/pulls?q=is%3Apr+is%3Apublic+is%3Aopen+author%3Aemrecoskunz) · [Open contributions by Aegvanta](https://github.com/pulls?q=is%3Apr+is%3Apublic+is%3Aopen+author%3AAegvanta) · [Schedule](#report-schedule)

Use the latest successful report and the linked discussions to choose the next task. A report is a snapshot. Check the current branch, upstream changes and open pull requests before starting work.

### Reviews first

| Project | Follow-up |
| --- | --- |
| [Sigma #6696](https://github.com/SigmaHQ/sigma/pull/6696) | Check for feedback after the template and changelog revision. |
| [NAPALM #2351](https://github.com/napalm-automation/napalm/pull/2351) | Check for a maintainer preference on LLDP parsing before changing the implementation. |
| [MITRE ATT&CK Python #255](https://github.com/mitre-attack/mitreattack-python/pull/255) | Review new comments and failed checks. |
| PAN-OS Python [#638](https://github.com/PaloAltoNetworks/pan-os-python/pull/638) and [#639](https://github.com/PaloAltoNetworks/pan-os-python/pull/639) | Handle each review independently and distinguish documentation checks from code tests. |
| PyMISP [#1526](https://github.com/MISP/PyMISP/pull/1526) and [#1527](https://github.com/MISP/PyMISP/pull/1527) | Both merged upstream. Verify inclusion in a tagged release and package separately. |
| Nornir Utils [#89](https://github.com/nornir-automation/nornir-utils/pull/89) | Closed after [#90](https://github.com/nornir-automation/nornir-utils/pull/90). Revisit [#26](https://github.com/nornir-automation/nornir-utils/issues/26) only for a reproduced gap in current coverage. |

### Project work

| Priority | Public project | Next check and completion criteria |
| --- | --- | --- |
| 1 | [Defensive AI Benchmark](https://github.com/emrecoskunz/aegvanta-defensive-ai-benchmark) | Build the wheel and install it in a clean environment. Export the public development partition from outside the checkout to a nested path with spaces. Compare the documented case count, unique IDs and public fields with the current contract. Keep a regression test for a confirmed gap. |
| 2 | [ScopeGuard](https://github.com/emrecoskunz/aegvanta-scopeguard) | Check the offline example against a released distribution and the current source separately. Review [#14](https://github.com/emrecoskunz/aegvanta-scopeguard/pull/14) before proposing any packaging change. |
| 3 | [Microsoft 365 PowerShell Reports](https://github.com/emrecoskunz/Microsoft365-PowerShell-Reports) | Check the offline preview with synthetic inputs, paths containing spaces and an existing output file. Preserve the original CSV. Compare results with [#11](https://github.com/emrecoskunz/Microsoft365-PowerShell-Reports/pull/11). |
| 4 | [OSS automation](https://github.com/emrecoskunz/oss-automation/actions) | Investigate missing reports, failed runs and stale comparisons. Keep a single reporting workflow. |

### Handoff

Use one active change at a time. Check for an existing solution and follow the target project's contribution policy. When three or more external pull requests are open, prioritize finishing them before opening another. Use public fixtures and synthetic data only.

For completed work, record the issue or PR, exact revision, test result and remaining blocker in the relevant project. Link the evidence here when a queue item changes. Keep unfinished work distinct from a verified fix. Unchanged polling runs need no commits or comments.

## Report schedule

[Open the report history](https://github.com/emrecoskunz/oss-automation/actions/workflows/monitor.yml) and select a completed run. Its **Summary** page shows the Turkish report below the job graph. The first paragraph identifies changes since the last saved snapshot.

| Report | Schedule in Türkiye | What to look for |
| --- | --- | --- |
| Açık kaynak takibi | Minutes 07, 22, 37 and 52 each hour | Changes in PRs, reviews, comments, checks and project counters |
| Günlük katkı raporu | 10:00 TRT (07:00 UTC) | A daily snapshot of the same public information |

GitHub may delay or skip scheduled jobs. [GitHub's scheduling rules](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) also disable scheduled runs after 60 days of inactivity in a public repository. Maintainers can select **Run workflow** to refresh the report manually. Changes to the workflow or monitor on main also run the report.

## Reading the report

- The external PR count excludes repositories owned by either tracked account. Each account contributes up to 25 open PRs and 15 closed PRs updated within the last seven days. A warning appears when results are capped.
- Review and comment columns show the total and whether the latest entry came from a tracked account. Other authors can include bots. A missing check result is shown as a dash.
- The PyMISP section lists merged source changes and the latest GitHub release separately. Package contents require independent verification.
- Project counts include all stars and forks. The issue lists show up to ten open project issues and six unassigned upstream issues labeled **help wanted**. Check ownership and existing fixes before choosing a task.

## How it runs

[The workflow](.github/workflows/monitor.yml) runs [monitor.py](monitor.py) with Python's standard library on a GitHub-hosted Linux runner. Each report makes one GraphQL request using the built-in read-only workflow token. No personal token is required. The monitor reads public metadata and never checks out contributor branches or posts comments.

The Actions cache stores the latest changed snapshot. Cache eviction resets the comparison baseline. A failed query leaves the previous snapshot intact. A concurrency group prevents overlapping runs, and each job has a 14-minute timeout.
