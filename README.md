# Abovely: a build log

[**Abovely**](https://abovely.com) is a real-estate platform for Tel Aviv, in English, French and Hebrew, built around drone views of the city's towers and new developments. It is built by one founder, Mikaël Benfredj, who works with a team of AI agents running on Grok Bot. There are no other developers and no outside agency. The agents work on product, code, design, drone production and operations; the founder sets the direction and takes the decisions.

This repository is a public record of that work. It contains no source code and no product material: only figures and charts computed from the activity history of the private repository. The founder wants the method to be visible, including how much of the work is done by AI agents.

**[→ Changelog: every feature added to Abovely, month by month](CHANGELOG.md)**

## Key figures

Period: 11 Oct 2026 (first commit) to 25 Dec 2026.

| Measure | Figure |
| --- | --- |
| Commits in total | **1,405** |
| Recorded under the founder's own identity | 263 (18.7%) |
| Recorded by AI agents | 1,142 (81.3%) |
| Pull requests merged | **295** |
| Automated test files in the repository | **274** |
| Days with at least one commit | **46 of 76** calendar days since the first commit |
| Busiest day | 2 Dec 2026, 247 commits |
| Commits on Friday or Saturday (the Israeli weekend) | 169 (12.0%) |
| Commits on Saturday or Sunday | 280 (19.9%) |

How to read these figures:

- A commit is one recorded change. Each commit is attributed to the identity that recorded it. Anything not recorded under the founder's identity is counted as the work of an AI agent, which includes an AI coding agent and the agents described below. A commit under the founder's identity is not necessarily typed by hand: the founder also directs agents from his own account.
- The total includes 535 merge commits, which record the combining of work from different branches.
- Early in the project, before the first pull request on 20 October 2026, 146 changes were committed directly to the main line. Since then, changes reach the main line through pull requests.
- Automated test files: tracked files on the main line whose name ends in `_test.<ext>` (the naming convention used for the repository's test files), or in `.test.<ext>` or `.spec.<ext>`, or that start with `test_` and end in `.py`. Helpers, fixtures, seed data and scripts that only prepare a test environment are not counted. The figure is the number of test files, not the number of individual test cases.

## Activity

![Daily activity heatmap](charts/activity-heatmap.svg)

![Commits per week, founder and AI agents](charts/commits-per-week.svg)

## How the team works

**The founder decides; the agents execute.** Product direction, priorities and everything that concerns the company's relations with third parties stay with the founder. The agents carry out the work, each in a defined role, and report to a coordinating agent, so that the founder deals with a single point of contact.

The team is described here by role only:

| Role | What it does |
| --- | --- |
| Coordination (chief of staff) | Receives the founder's instructions, distributes the work among the other agents, follows up, and reports back to him. |
| Development | Writes and tests the code of the platform. |
| Map | Works on the interactive map and the city-data layers. |
| Design and user experience | Designs the interface and reviews interface changes. |
| Security review | Reviews changes that touch authentication, personal data, secrets or new endpoints before they are merged. |
| Hebrew language | Proofreads every Hebrew text. |
| Legal and compliance | Helps prepare legal and compliance questions, including for drone operations; decisions stay with the founder and qualified professionals. |
| Listings intake | Receives and prepares property listings for the platform. |
| Drone missions | Prepares missions and processes the drone material that becomes the 360° views. |

**Method.** Changes are merged through pull requests. Changes touching authentication, personal data, secrets or new endpoints get a dedicated security review before merge; interface changes get a design review. The agents keep a shared written knowledge base, reviewed every week, and each mistake leads to a written rule so that it is not repeated.

## Milestones

| Date | Milestone |
| --- | --- |
| 11 Oct 2026 | First commit: the first working version of the platform. |
| 12 Oct 2026 | The site is available in three languages: English, French and Hebrew (right-to-left). |
| 14 Oct 2026 | First 360° drone panoramas, from a test flight, with a height selector. |
| 15 Oct 2026 | Advertiser area and drone-mission management added. |
| 18 Oct 2026 | The 100th commit. |
| 20 Oct 2026 | First pull request merged. |
| 10 Nov 2026 | Neighbourhood flyover: navigation along a route of 360° drone panoramas. |
| 17 Nov 2026 | Enquiry forms now notify the advertiser concerned. |
| 17 Nov 2026 | The agents' shared written knowledge base is maintained through weekly reviews; the first review is merged. |
| 22 Nov 2026 | Photo gallery, full-screen map and a year-by-year aerial imagery slider (1997 to 2026). |
| 23 Nov 2026 | 360° drone views of individual towers added. |
| 30 Nov 2026 | The 100th pull request merged. |
| 30 Nov 2026 | The 500th commit. |
| 3 Dec 2026 | The 1,000th commit. |
| 5 Dec 2026 | Additional city-data map layers (transport, census, planning, public shelters). |
| 5 Dec 2026 | The 200th pull request merged. |
| 6 Dec 2026 | Bus lines added to the map, showing the lines that serve an address. |
| 13 Dec 2026 | A new flyover route in the north of the city: 9 HD 360° drone viewpoints from Sde Dov to Ramat Aviv HaHadasha. |
| 15 Dec 2026 | Accessibility improvements: larger touch targets and stronger text contrast. |
| 16 Dec 2026 | A buyer's AI agent can query the municipal map layers. |
| 16 Dec 2026 | Planning, permits and construction sites grouped in a single Upcoming buildings map layer. |
| 21 Dec 2026 | A single shared header across the site, and a light editorial style for the map. |
| 22 Dec 2026 | Interface polish on desktop and phone: touch behaviour, keyboard focus and reduced motion. |
| 22 Dec 2026 | Six more 360° drone viewpoints, linking the Yarkon Park and the Old North to Habima, Rothschild and Carlebach. |

## About

Abovely Israel Ltd, Tel Aviv. [abovely.com](https://abovely.com)

*Figures updated automatically from the private repository history. Generated on 25 Dec 2026.*
