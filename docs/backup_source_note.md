# Backup source note: Jooble API

| Item | Answer |
| :--- | :--- |
| Source | Jooble API (`https://kz.jooble.org/api/{KEY}`) |
| Method | Script `collection/collect_jooble.py` run via `%run collection/collect_jooble.py` in `jooble_backup_src.ipynb`; uses `requests` and `pandas`, writes to SQLite (`data/raw/jooble_vacancies.db`) and exports to CSV (`data/raw/jooble_vacancies_raw.csv`) |
| Key input | Interactive prompt (`Jooble API key` via `getpass`) or `JOOBLE_KEY` environment variable; key is not stored in the notebook or script |
| Run & stop | 92 requests completed; hit HTTP `429` retry waits and stopped with `KeyboardInterrupt` |
| Saved output | `data/raw/jooble_vacancies_raw.csv` with 687 rows, 13 columns, and 687 unique `id` values; sample rows in the notebook show `title`, `company`, `location` (`Удаленно`, `Алматы`), and `updated` |

Collected: 2026-12-17.
