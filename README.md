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

### New work across repositories

Read [the project instructions](AGENTS.md) and the latest successful report. The `Issue shortlist` line in the report job log also lists the current candidates. The report rotates the starting project by hour and shows one issue per eligible repository. Skip the last repository worked on even if it appears first. Shortlist order alone does not track completed work.

Check the issue, recent discussion, open and closed PRs, current code and the project's AI policy. Skip claimed work and changes that need a maintainer decision. The report cannot detect every duplicate. For example, check [NAPALM #2353](https://github.com/napalm-automation/napalm/pull/2353) before spending time on [#2352](https://github.com/napalm-automation/napalm/issues/2352). Leave [jsonschema #442](https://github.com/python-jsonschema/jsonschema/issues/442) on hold pending agreement on the public API.

### Project work

Choose one reproducible user problem at a time. Start with new reports or a specific mismatch between documented and observed behavior. Compare the affected files, dependencies and environment with the last result. Skip completed checks when those inputs are unchanged. A different commit in an unrelated file does not justify rebuilding the project.

| Reference | Public project | When to resume |
| --- | --- | --- |
| 1 | [Defensive AI Benchmark](https://github.com/emrecoskunz/aegvanta-defensive-ai-benchmark) | [PRs #14–#19](https://github.com/emrecoskunz/aegvanta-defensive-ai-benchmark/compare/3ce85a2...db5f1b4) merged. [CI at db5f1b4](https://github.com/emrecoskunz/aegvanta-defensive-ai-benchmark/actions/runs/52940198161) passed 250 tests on each Linux and Windows job with Python 3.10 and 3.13, plus distribution checks. Resume only for a new user report, confirmed regression or review request. |
| 2 | [ScopeGuard](https://github.com/emrecoskunz/aegvanta-scopeguard) | The offline example passed on `ace1d02`. Resume the source distribution check when build dependencies are available. Check [#14](https://github.com/emrecoskunz/aegvanta-scopeguard/pull/14) before proposing packaging changes. |
| 3 | [Microsoft 365 PowerShell Reports](https://github.com/emrecoskunz/Microsoft365-PowerShell-Reports) | Runtime verification of [#11](https://github.com/emrecoskunz/Microsoft365-PowerShell-Reports/pull/11) needs PowerShell. When available, use synthetic inputs, a path with spaces and a pre-existing CSV. Confirm that the file is preserved. |
| 4 | [OSS automation](https://github.com/emrecoskunz/oss-automation/actions) | Investigate missing reports, failed runs and stale comparisons. Keep a single reporting workflow. |

### Handoff

When a candidate is blocked, assigned or already fixed, move to the next one. For a confirmed bug, capture a failing example, apply a focused fix and rerun that example. Record the revision, evidence and next step with the change. Check for an existing solution and follow the target project's contribution policy. The number of open external pull requests does not limit new contributions. Address actionable reviews first, then move on to an independent user problem while other work awaits maintainers. Check upstream ownership, contribution guidance and AI policies before preparing a focused change. Submit only when authorized and supported by regression evidence. Use public fixtures and synthetic data only.

For completed work, record the issue or PR, exact revision, test result and remaining blocker in the relevant project. Link the evidence here when a queue item changes. Keep unfinished work distinct from a verified fix. Unchanged polling runs need no commits or comments.

## Report schedule

[Open the report history](https://github.com/emrecoskunz/oss-automation/actions/workflows/monitor.yml) and select a completed run. Its **Summary** page shows the Turkish report below the job graph. The first paragraph identifies changes since the last saved snapshot.

| Report | Schedule in Türkiye | What to look for |
| --- | --- | --- |
| Açık kaynak takibi | Minutes 07, 22, 37 and 52 each hour | Changes in PRs, reviews, comments, checks and project counters |
| Günlük katkı raporu | 10:00 TRT (07:00 UTC) | A daily snapshot of the same public information |
| Recovery check | 10:03 TRT (07:03 UTC) | Refresh the snapshot and recover a missing daily summary |

GitHub may delay or skip scheduled jobs. [GitHub's scheduling rules](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) also disable scheduled runs after 60 days of inactivity in a public repository. Changes to the workflow or monitor on main also run the report.

### Recover a delayed report

Check [run history](https://github.com/emrecoskunz/oss-automation/actions/workflows/monitor.yml) for the latest success and any pending jobs. The first successful refresh after 10:00 TRT also supplies the daily summary if today's marker is absent from the cache. Look inside the run summary even if the run title is "Açık kaynak takibi". The hourly cloud task checks for a gap of more than 45 minutes or a missing daily report after 10:15 TRT. If permitted, it can request one run on `main` when the queue is empty and no manual run was requested in the past hour. A delayed scheduled event may still arrive later.

For manual recovery, select **Run workflow** on `main`. Leave the daily option off for a regular refresh. Select it only to recover a missing daily report. Check the trigger in the summary and the UTC start time in the job log. A successful manual dispatch verifies the report job only. Check for a **Scheduled** event to confirm that automatic delivery resumed.

## Reading the report

- The external PR count excludes repositories owned by either tracked account. Each account contributes up to 25 open PRs and 15 closed PRs updated within the last seven days. A warning appears when results are capped.
- Review and comment columns show the total and whether the latest entry came from a tracked account. Other authors can include bots. A missing check result is shown as a dash.
- The PyMISP section lists merged source changes and the latest GitHub release separately. Package contents require independent verification.
- Project counts include all stars and forks. The report reads up to ten open issues from the tracked projects. It also samples up to twelve **help wanted** issues across the upstream projects and up to eight **bug** issues per additional project, updated within 180 days. It excludes assigned or locked issues, archived projects and issues with a linked open fix. The comparison uses the full public sample, so hourly reordering alone does not count as progress.

## How it runs

[The workflow](.github/workflows/monitor.yml) runs [monitor.py](monitor.py) with Python's standard library on a GitHub-hosted Linux runner. Each report makes one GraphQL request using the built-in read-only workflow token. No personal token is required. The monitor reads public metadata and never checks out contributor branches or posts comments.

The Actions cache stores the latest changed snapshot and the local date of the daily report. Cache eviction resets the comparison baseline. A failed query leaves the previous snapshot intact. A concurrency group prevents overlapping runs, and each job has a 14-minute timeout.
