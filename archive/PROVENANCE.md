# Provenance

`tour_occ_nim-total-i551-i553.tsv.gz` (sha256 49469c66e34f861d016db2d96400eb5c36363e80017cee7451bb460f50b4ce7b): first of six extracts from Eurostat's table "Nights spent at tourist accommodation establishments - monthly data" (tour_occ_nim, https://doi.org/10.2908/TOUR_OCC_NIM), taken from its API on 27 December 2026 with User-Agent `DataHub (+https://datahub.io)`: number of nights (NR), from January 2000. In the file names, `total`, `for` and `dom` are all guests, guests who live abroad and guests who live in the country; `i551` hotels, `i552` holiday and short-stay accommodation, `i553` campsites, `i551-i553` all three.

They are snapshots; the scheduled job updates `data/` only.

Licence: Eurostat allows reuse, commercial or not, with credit (https://ec.europa.eu/eurostat/help/copyright-notice). This dataset is CC BY 4.0. Eurostat is not responsible for the result.

Changes made: the six joined into one row per country and month; totals and shares over 12 months worked out; older make-ups of the EU, the United Kingdom (stops in 2020) and Liechtenstein, Moldova and Kosovo (few figures) left out; Greece coded GR. No figure altered.
