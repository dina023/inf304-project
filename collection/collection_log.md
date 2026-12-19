# Collection log

| Source | Role | Method | Script | Raw file | Rows | Date of run |
| --- | --- | --- | --- | --- | --- | --- |
| 9 public Telegram channels | main | Web API (Telethon) + SQLite | `collect_telegram.py` | `data/raw/telegram_posts_masked.db`, `telegram_posts_team.csv` | 8,252 posts | 2026-12-17 (post dates 2021-08-15 to 2026-12-17) |
| GitHub REST API, users in Kazakhstan | second source (merged) | Web API | `collect_github_repos.py` | `data/raw/github_repos_raw.csv` | 7,111 repositories | see the GitHub run date in the team's notes |
| Jooble API | backup only | Web API | `collect_jooble.py` | `data/raw/jooble_vacancies_raw.csv` (backup pilot) | 687 (collected 2026-12-17, separate from main table) | see `docs/backup_source_note.md` |

Generated (synthetic) rows: **0**. The column `is_generated` is 0 for every row of `data/clean/main_jobs.csv`.

Notes
* `collect_telegram.py` keeps the unmasked `text` column in a private SQLite file that is **not** in this repository (`*.db` is ignored by git, except the masked copy). `make_masked_sqlite.py` builds the public copy without that column.
* The Telegram script reads at most 1,500 newest posts per channel in one run; it is not a daily repeated collection.
* API keys, `tg_session.session` and the `private/` folder are never committed (see `.gitignore`).
