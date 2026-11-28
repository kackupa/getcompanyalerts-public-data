# New company registers: sources, dates and research resources

Published by [Company Alerts](https://getcompanyalerts.com/), an independent service that matches newly registered companies to a business profile. This repository provides dated aggregate import counts and free research resources. It is a first-party publication, not an official register or independent product review.

## For an accountancy practice

Start with the [accountant search recipes](ACCOUNTANT-SEARCH-RECIPES.md): choose a client-sector SIC code, repeat an official incorporation-date search and keep a research note. The [full accountant guide](https://getcompanyalerts.com/guides/new-company-alerts-for-accountants) explains the checks and matching option. A company registration is a reason to research a business, not evidence that it wants an accountant.

## Research newly registered companies

- [Download the free Excel research-note template](templates/new-company-research-notes.xlsx?raw=true): separate accountant and web-designer sheets for recording official sources, relevant evidence, unknowns and a research decision. No account or macros. Keep completed copies private.
- [Find newly registered companies using official sources](https://getcompanyalerts.com/guides/find-newly-registered-companies): registration dates, activity, company identifiers and a practical review routine.
- [Companies House Follow or new-registration discovery?](https://getcompanyalerts.com/guides/companies-house-alerts-new-companies): distinguish filing updates for a company you select from finding new incorporations.
- [New-company research for accountants](https://getcompanyalerts.com/guides/new-company-alerts-for-accountants): a sample practice brief and evidence to check before treating a registration as relevant.
- [New-company research for web designers](WEB-DESIGN-RESEARCH-WORKSHEET.md): a copyable agency brief and evidence table, with the [full guide](https://getcompanyalerts.com/guides/new-company-alerts-for-web-designers). A registration does not establish a website need or project budget.
- [Country sources and date windows](COUNTRY-SOURCES.md): the source links recorded in this snapshot, with their individual cutoffs.
- [Manual research versus alerts](https://getcompanyalerts.com/guides/manual-company-research-vs-alerts): compare the work before deciding whether a paid routine helps.

The guides and downloads are free without an account. A company registration does not establish trading, budget, buying intent or permission to contact a person. No outreach is sent by this repository.

## Imported registration snapshot: 26 November 2026

Captured at **2026-11-26T16:39:45.589371+00:00 UTC**. Counts describe records retained in Company Alerts, grouped by their stored registration dates. They are **not national formation totals**. The rolling retention window starts on **27 October 2026**.

| Country | Source-specific seven-day window | Imported records | Whole window within retention? |
| --- | --- | ---: | --- |
| Belgium | 2026-11-17 to 2026-11-23 | 898 | Yes |
| Czechia | 2026-11-19 to 2026-11-25 | 523 | Yes |
| Estonia | 2026-11-18 to 2026-11-24 | 403 | Yes |
| Finland | 2026-11-19 to 2026-11-25 | 477 | Yes |
| France | 2026-11-19 to 2026-11-25 | 1634 | Yes |
| Ireland | 2026-11-10 to 2026-11-16 | 484 | Yes |
| Norway | 2026-11-19 to 2026-11-25 | 570 | Yes |
| Poland | 2026-11-19 to 2026-11-25 | 1244 | Yes |
| Romania | 2026-10-28 to 2026-11-03 | 932 | Yes |
| Serbia | 2026-10-25 to 2026-10-31 | 138 | No |
| Slovakia | 2026-11-18 to 2026-11-24 | 309 | Yes |
| Spain | 2026-11-19 to 2026-11-25 | 500 | Yes |
| Sweden | 2026-11-16 to 2026-11-22 | 1600 | Yes |
| Switzerland | 2026-11-19 to 2026-11-25 | 422 | Yes |
| United Kingdom | 2026-11-19 to 2026-11-25 | 14161 | Yes |

The rows use different date windows and incomplete imported coverage. Do not rank countries or calculate national growth from this table. Serbia's displayed period starts before the retention boundary, so its count covers only the retained part. Zero earlier-period records in the download mean none were present in our imports; they do not establish zero formations. A missing earlier comparison is recorded as null rather than zero.

Denmark is excluded from this publication pending a separate review of its register restrictions. The source file's country list is frozen and is narrower than the service's connected-source coverage. A source update may describe a business registered earlier, so import time and registration date remain separate.

## Download and verify

- [Country counts, source dates and definitions (JSON)](snapshots/20261126T163945Z/company-registrations.json).
- [Country-count table (CSV)](snapshots/20261126T163945Z/company-registrations.csv).
- [Original dated publication](https://getcompanyalerts.com/insights/company-registration-snapshot-2026-11-26).
- [Field definitions and comparison limits](METHOD.md).

The saved JSON and CSV are byte-for-byte copies of the site's already-public downloads. They contain country aggregates and source metadata, without individual company records, names, identifiers, contacts, customer information or match assessments.

Run `python verify.py` with Python 3.9 or later. It uses the standard library and no network. It checks file hashes, the aggregate field allowlist, UTC capture/import times, source-specific date windows, retention flags, numeric relationships and CSV/JSON agreement. These checks establish internal consistency, not completeness or accuracy against every national register.

Suggested citation: **Company Alerts, imported registration snapshot, 26 November 2026, 16:39:45 UTC**, linking to this dated snapshot and its [source attribution](COUNTRY-SOURCES.md). See [reuse and source rights](REUSE.md). No source endorses Company Alerts.

## Where matching fits

Company Alerts uses a business profile to assess registrations from supported sources and emails qualifying matches. It does not establish that a company wants a supplier or adviser. Review [how it works](https://getcompanyalerts.com/how-it-works), an [illustrative email](https://getcompanyalerts.com/example) and [current coverage](https://getcompanyalerts.com/coverage) before choosing whether to [try the existing free trial](https://getcompanyalerts.com/#signup).

This is a static publication. No automatic update schedule or fixed number of matches is promised. For corrections, open an issue with the snapshot date and field concerned, keeping private business details out of public issues, or use [hello@getcompanyalerts.com](mailto:hello@getcompanyalerts.com).

## New-company research for accountants

Client-sector SIC examples, an official Companies House search routine and a reusable research note. [Open the practical search sheet](ACCOUNTANT-SEARCH-RECIPES.md), with source links and the full accountant guide.

Published by the service operator. This educational resource does not alter the dated aggregate data or establish independent endorsement.
