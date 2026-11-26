# Method and field definitions

The frozen publication was captured at 16:39:45 UTC on 26 November 2026. It counts stored company identifiers by country and stored first-registration date, using the already-public Company Alerts export. This repository does not run new register queries or access customer accounts.

- `as_of_utc`: capture timestamp, not the registration date of every record.
- `retention_start`: start of the rolling retained window, 27 October 2026.
- `definition`: scope of the counted imported population.
- `excluded_countries`: countries deliberately omitted from this publication; Denmark (`DK`) in this capture.
- `countries`: aggregate country rows. Each row includes the country/code, stored source label/link, last import time and whether an import error was recorded.
- `source_cutoff`: available source date used as a cutoff; null means none was supplied in this export.
- `period_start` / `period_end`: inclusive seven-day registration-date interval for that country. If no source cutoff was supplied, this export uses the complete day before capture as its end.
- `records`: retained records with stored registration dates in that interval. It is not a national formation count.
- `period_complete_in_retention`: whether the whole displayed interval lies inside the retained window. If false, only the retained part can contribute records.
- `previous_start` / `previous_end`: immediately preceding seven-day interval.
- `previous_records`: imported records in that earlier interval, or null where the full comparison lies outside retention. Zero means none were present in our imported subset.
- `retained_records`: all retained records for the country, not just the displayed seven-day interval.
- `with_activity_or_codes`: retained records with an activity description or classification. It does not prove that the activity is current, that the company is trading or that it needs a service.

The JSON retains the full aggregate flags. The original CSV exposes the country/date/count/source columns; null fields are empty cells. Compare the JSON retention flags before interpreting CSV periods.

Different source cutoffs, legal forms, publication methods, available activity and import coverage limit comparisons. Do not turn these rows into a national growth ranking, sum overlapping time windows or treat registration as buying intent. Some recent connectors have no earlier records in the retained imports.

The verifier checks structural and numerical consistency with this frozen capture. It cannot establish complete extraction from a register, current legal status, demand for a service or the quality of a model match.
