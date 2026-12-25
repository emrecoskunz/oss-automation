# OSS automation

[![Public OSS monitor](https://github.com/emrecoskunz/oss-automation/actions/workflows/monitor.yml/badge.svg)](https://github.com/emrecoskunz/oss-automation/actions/workflows/monitor.yml)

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
