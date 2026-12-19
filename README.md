# INF304 Final Project: which skills do IT jobs in Kazakhstan ask for, and how often is AI mentioned?

Team: Dina, Kamshat, Rahila. Topic A2.

**Main data:** public Telegram channels (Web API with Telethon + SQLite). **Second source:** GitHub (Web API). **Backup:** Jooble API.

## Files

| Path | What it is |
| --- | --- |
| `report.pdf` | Final report (11 pages + appendix) |
| `slides.pdf` | Defence slides (9 slides, about 10 minutes) |
| `analysis.ipynb` | The whole analysis in one notebook; runs from top to bottom without errors |
| `dina_analysis.ipynb` | Part 1: collection log, cleaning, regex features, wrangling, data dictionary |
| `kamshat_analysis.ipynb` | Part 2: functions and NumPy, aggregation, Junior/Senior model |
| `rahila_analysis.ipynb` | Part 3: backup source, time series, 9 charts, ethics checks |
| `collection/` | Collection scripts (Telegram, GitHub, Jooble, masked SQLite builder) and `collection_log.md` |
| `data/raw/` | Raw data as collected (Telegram SQLite + CSV, GitHub CSV) |
| `data/clean/` | Clean tables, cleaning log, regex validation files |
| `data/data_dictionary.csv` | Every column: meaning, type, unit, source |
| `figures/`, `results/` | Charts and the JSON files with the numbers used in the report |
| `docs/` | Backup source note, notes for the defence |

## How to run

```bash
pip install -r requirements.txt
jupyter nbconvert --to notebook --execute analysis.ipynb --output analysis.ipynb
```

Run from this folder. Order if you use the three notebooks: `dina_analysis.ipynb` first (it writes `data/clean/`), then the other two.
The collection scripts need your own keys as environment variables (`TG_API_ID`, `TG_API_HASH`, `GITHUB_TOKEN`, `JOOBLE_KEY`). Never commit keys, `tg_session.session` or the `private/` folder.

## Before you submit (checklist)

1. Read `analysis.ipynb` completely. Each member must explain at least three cells of the others at the defence (`docs/defence_notes.md`).
2. Add `data/raw/jooble_vacancies_raw.csv` (687 rows according to your team document) and fill in the robots.txt date in `docs/backup_source_note.md`.
3. Open `data/clean/regex_validation_checked.csv`: the 30-row check was done by the AI assistant; re-check at least 10 rows yourselves.
4. Sign the contribution table (report section 9), and correct it if the real split of work was different.
5. Submit 48 hours before the defence: one ZIP or this repository.

Русская заметка: все числа в отчёте берутся из `results/*.json`, которые пишут ноутбуки. Если вы пересоберёте данные, перезапустите `analysis.ipynb`, а потом пересоберите отчёт.
