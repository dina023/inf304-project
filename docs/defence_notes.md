# Notes for the defence (10 min + 5 min questions to every member)

Time plan: Dina about 3 min (slides 2 and 3), Rahila about 3.5 min (slides 4, 5, 6, 8), Kamshat about 3.5 min (slides 7 and 9). Intro: whoever is free.
The teacher may ask any member about **any** part, including code, and may ask to run a collection script or a notebook cell live.

## Three cells everybody must be able to explain from the others' parts

| You are | Read these cells | Where |
| --- | --- | --- |
| Dina | the Junior/Senior model cells (baseline, logistic regression, leakage check); the groupby / pivot_table / crosstab cells; chart 2 (rolling mean and AI share) | `kamshat_analysis.ipynb` sections 2 and 3; `rahila_analysis.ipynb` sections 2 and 3 |
| Kamshat | the cleaning cells (duplicates, vacancy and IT filters); the `SKILLS` regex dictionary; the merge Telegram x GitHub | `dina_analysis.ipynb` sections 2 to 6 |
| Rahila | the `normalize_text` and duplicate cells; the `detect_level` function; the train/test split and the baseline | `dina_analysis.ipynb`; `kamshat_analysis.ipynb` section 3 |

## Questions you should expect

* **Why is the clean table 4,658 rows, not about 7,000?** The cleaning log shows each step: 469 duplicates, 1,726 non-vacancy posts, 1,249 non-IT posts. The early estimate was before these filters.
* **Is this repeated collection?** No. One run on 17 Dec 2026 reads the newest 1,500 posts per channel. Old months are thin, so we use shares for trends.
* **Why is the baseline accuracy already 0.69?** Senior posts are the majority; macro F1 (0.41 vs 0.78) is the fair comparison.
* **What is data leakage here?** The label is made from words like junior and senior in the title. Features must not contain those words; the notebook asserts it. The words-only model removes the label words, but words like "basic knowledge" still hint at junior level.
* **How good is your regex?** 30 random rows were read: 1 error left (a #java hashtag on a Go job). The same sample was used to fix rules, so the real error rate is probably higher.
* **Why is the AI share so high?** The regex counts any mention (AI, ML, LLM, GPT, neural networks), including company descriptions.
* **What personal data do you hold?** None in the analysed table: phones, e-mails, @usernames and profile links are masked; GitHub has only city and language. Law No. 94-V.
* **Why was a post at 13:00 so common?** About 600 of the 926 posts at that hour come from one channel (@devkz_jobs) with scheduled posting.
* **What would you do next?** Daily collection for three weeks, add Jooble as a check, separate "AI as a required skill" from "AI in the company text".
