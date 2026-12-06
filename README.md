# GTA 6 PC Watch Data

Source-linked research data and a calendar-day calculator for comparing Rockstar releases.

The [GTA 6 PC Watch website](https://gta6pcwatch.com/) provides the editorial context and source-check history.

| Resource | Contents |
| --- | --- |
| [Publisher release schedules](data/publisher-release-schedules.csv) | Selected GTA VI, Judas and NBA 2K27 rows from Take-Two earnings releases, with publication dates, review dates and source URLs. |
| [Historical release milestones](data/release-milestones.csv) | Console, Windows and Steam dates for GTA V and Red Dead Redemption 2, with separate source fields. |
| [Release verification checklist](verification-checklist.md) | How to distinguish an announced platform, a dated launch and a purchasable listing. |
| [Calendar-day calculator](tools/release_gaps.py) | Reproduces the three historical intervals using Python’s standard library. |

Run `python tools/release_gaps.py` to emit the historical intervals as CSV.

## Interpretation and citation

The schedules preserve platform and release-date fields separately. TBA is an explicit source value. Games absent from a selected report contribute no row. Historical intervals describe only the listed releases. The Steam date for GTA V uses the original PC edition now called Legacy.

Citation: GTA 6 PC Watch, *GTA 6 PC Watch Data*. Cite the specific file and Git commit or permalink, and give your access date.

The original calculator and documentation are provided under the [MIT license](LICENSE). The CSVs record factual fields and provenance. Third-party source documents and trademarks remain subject to their respective rights. This is an independent project.
