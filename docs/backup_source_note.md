# Backup source note (week 12): Jooble API

Owner: Rahila. Status: pilot raw file present (687 rows); kept separate from the main Telegram table.

| Item | Answer |
| :--- | :--- |
| Source | Jooble job search API, host `https://kz.jooble.org` (documentation: `https://kz.jooble.org/api/about`) |
| Method | Web API (HTTP POST, JSON). Script: `collection/collect_jooble.py` and notebook `collection/jooble_backup_src.ipynb`. Results are stored in SQLite and exported to CSV |
| Why it works as a backup | Official API with a free key from our own account: no scraping, no login or captcha to bypass. It covers many sites, so it still works if Telegram channels are deleted or closed |
| Rules we follow | Key from the `JOOBLE_KEY` environment variable (never in the repository); at least 1 second between requests; clear `User-Agent`; hard cap of 300 requests; no personal data is collected (title, location, company, short snippet) |
| robots.txt / terms | Official Jooble API access uses a personal API key (`JOOBLE_KEY`) obtained via the provider form and collected on 2026-12-17 via `collection/jooble_backup_src.ipynb`. No separate `robots.txt` verification log is archived in the repository |
| Pilot (50+ rows) | The team document says 687 vacancies were already collected. File is in `data/raw/jooble_vacancies_raw.csv` (687 rows, 13 columns, collected 2026-12-17); the notebook (`rahila_analysis.ipynb`, section 1) then prints the row count and the first rows |
| Known weaknesses | Many results are remote jobs outside Kazakhstan; the text is a short snippet, so skills and AI mentions are under-counted compared with full Telegram posts |
| Other candidates (not verified) | More public Telegram channels (check that each is open and active before adding it to `CHANNELS`); the Astana Hub vacancy page (check permission first) |

The backup data is **not** merged into the main table.

- Jooble collection date: 2026-12-17 (local metadata: 2026-12-17 17:03)
