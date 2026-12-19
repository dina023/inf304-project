"""
make_masked_sqlite.py  -  builds the SQLite file that is SAFE to submit.

Why: collect_telegram.py stores the collected posts in SQLite (data/raw/telegram_posts.db).
That file also holds the UNMASKED `text` column, so it stays private (*.db is in .gitignore).
This script makes a copy WITHOUT the unmasked text column, so the team can show the
SQLite evidence in the ZIP / GitHub without publishing personal data.

Run from the repository root:
    python collection/make_masked_sqlite.py

Source (first one that exists):
    1. data/raw/telegram_posts.db            (original database written by collect_telegram.py)
    2. data/raw/telegram_posts_team.csv      (export of the same posts, already without `text`)

Output:
    data/raw/telegram_posts_masked.db        (table `posts` + table `meta`)
    data/raw/telegram_posts_team.csv         (same posts, profile links masked)
"""
import os
import re
import sqlite3

import pandas as pd

ORIGINAL_DB = "data/raw/telegram_posts.db"
TEAM_CSV = "data/raw/telegram_posts_team.csv"
MASKED_DB = "data/raw/telegram_posts_masked.db"
COLUMNS = ["id", "channel", "message_id", "date", "text_clean", "views",
           "forwards", "reactions", "has_media", "collected_at"]

# same patterns as collection/collect_telegram.py
PHONE_RE = re.compile(r"\+?\d[\d\-\s\(\)]{8,}\d")
EMAIL_RE = re.compile(r"[\w\.\-+]+@[\w\-]+\.[\w\.\-]+")
MENTION_RE = re.compile(r"(?<!\w)@\w{3,}")
PROFILE_LINK_RE = re.compile(r"(?i)\b(t\.me|telegram\.me|wa\.me|linkedin\.com/in)/\S+")


def mask_personal(text):
    """Hide e-mails, phones, @usernames and profile links (t.me/..., wa.me/..., linkedin.com/in/...)."""
    text = EMAIL_RE.sub("[email]", text)
    text = PHONE_RE.sub("[phone]", text)
    text = MENTION_RE.sub("[user]", text)
    return PROFILE_LINK_RE.sub(r"\1/[user]", text)


def load_source():
    if os.path.exists(ORIGINAL_DB):
        con = sqlite3.connect(ORIGINAL_DB)
        df = pd.read_sql(f"SELECT {', '.join(COLUMNS)} FROM posts", con)
        con.close()
        return df, "data/raw/telegram_posts.db (original SQLite written by collect_telegram.py)"
    df = pd.read_csv(TEAM_CSV)[COLUMNS]
    return df, "data/raw/telegram_posts_team.csv (export of the collected SQLite table, without the unmasked text)"


def main():
    df, source = load_source()
    before = df["text_clean"].fillna("")
    df["text_clean"] = before.map(mask_personal)
    changed = int((df["text_clean"] != before).sum())

    df.to_csv(TEAM_CSV, index=False, encoding="utf-8")
    if os.path.exists(MASKED_DB):
        os.remove(MASKED_DB)
    con = sqlite3.connect(MASKED_DB)
    con.execute("""CREATE TABLE posts(
        id TEXT PRIMARY KEY, channel TEXT, message_id INTEGER, date TEXT,
        text_clean TEXT, views INTEGER, forwards INTEGER, reactions INTEGER,
        has_media INTEGER, collected_at TEXT)""")
    df.to_sql("posts", con, if_exists="append", index=False)
    con.execute("CREATE INDEX idx_posts_channel ON posts(channel)")
    con.execute("CREATE TABLE meta(key TEXT, value TEXT)")
    con.executemany("INSERT INTO meta VALUES (?, ?)", [
        ("built_from", source),
        ("rows", str(len(df))),
        ("note", "unmasked `text` column removed; phones, e-mails, @usernames and profile links masked"),
    ])
    con.commit()
    con.close()
    print(f"Source: {source}")
    print(f"{len(df)} rows -> {MASKED_DB} and {TEAM_CSV}; {changed} rows changed by the second masking pass")


if __name__ == "__main__":
    main()
