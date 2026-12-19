# INF304 Final Project: IT Job Skills and AI Mentions in Kazakhstan (Topic A2)

Team: Dina, Kamshat, Rahila  
Data sources: Public Telegram channels (main, Telethon + SQLite), GitHub REST API (merged second source), Jooble API (backup pilot).

## Repository Structure

| Path | Description |
| --- | --- |
| report.pdf | Final report (13 pages including appendices) |
| slides.pdf | Defence presentation (12 slides, ~10 minutes) |
| analysis.ipynb | End-to-end reproducible analysis notebook |
| dina_analysis.ipynb | Part 1: collection log, cleaning, regex features, wrangling, data dictionary |
| kamshat_analysis.ipynb | Part 2: functions, NumPy aggregations, Junior/Senior modelling |
| rahila_analysis.ipynb | Part 3: backup source notes, time series, 9 charts, ethics/privacy checks |
| collection/ | Collection scripts (collect_telegram.py, collect_github_repos.py, collect_jooble.py, masked SQLite builder) and collection_log.md |
| data/raw/ | Raw datasets (Telegram SQLite + CSV, GitHub CSV, Jooble backup CSV) |
| data/clean/ | Cleaned datasets, cleaning log, regex validation files |
| data/data_dictionary.csv | Column definitions: meaning, data type, units, source |
| figures/, results/ | Generated charts and JSON summary metrics used in the report |
| docs/ | Backup source note and defence notes |

## How to Run

bash
pip install -r requirements.txt
jupyter nbconvert --to notebook --execute --inplace analysis.ipynb


Run commands from the repository root. If running the individual notebooks, execute dina_analysis.ipynb first (it generates data/clean/), followed by kamshat_analysis.ipynb and rahila_analysis.ipynb.

Security & Privacy: API credentials (TG_API_ID, TG_API_HASH, GITHUB_TOKEN, JOOBLE_KEY) are provided via environment variables and are not stored in the repository; tg_session.session and private/ are excluded via .gitignore.
