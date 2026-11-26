# Day 1 — Spending summariser

Phase 1. About 30 to 45 minutes. Write a small script that summarises a month of spending from a CSV export.

## Brief

Export a month of Monzo transactions as a CSV and put it in this folder. Real exports are gitignored (`*.csv`), so your bank data will not be committed.

If you do not want to use real data yet, practise with `sample_transactions.example.csv` in this folder. It uses Monzo-like headers and clearly fake rows.

Write `spend.py` so it prints:

1. Your total spend
2. Your spend by category, biggest first
3. Your top 5 merchants

A starter skeleton is already in `spend.py`. Fill in the functions yourself. It is not a solution.

Monzo export column names commonly include `Amount`, `Category`, and `Name` — open the file and check your header row before you write any code. They can differ between exports.

In Monzo exports, spending is usually a **negative** `Amount`. Incoming payments (salary, refunds, transfers in) are positive. Decide how you will treat those when you calculate "total spend".

## What you'll learn

- Reading files with `csv.DictReader`
- Dictionaries for totals
- `sorted()` with a `key`
- Turning text into numbers with `float()`
- Negative amounts meaning spending in Monzo exports

## Rules

1. Write the first version yourself.
2. Use Cursor's AI only to explain errors, not to write the code.
3. Then ask it to suggest **one** improvement, and make sure you can explain every line it adds.

## Stretch goal

Rewrite it in pandas with `groupby` and compare the two versions. Pandas is the tool you'll use for most AI and data work. You can put the pandas version in `spend_pandas.py` if you want to keep both.

## Explain it back

Before you mark the day done, answer these out loud or in this README:

1. Why `DictReader` rather than `reader`?
2. What does `key=lambda` do in `sorted()`?
3. What breaks if a row's `Amount` is blank, and how did you handle it?

## Done when

- [ ] `python spend.py` prints total spend, spend by category (biggest first), and the top 5 merchants
- [ ] Blank or missing `Amount` values do not crash the script
- [ ] I can explain every line, including any AI-suggested improvement
- [ ] I have answered the three explain-it-back questions
- [ ] (Stretch) I have a pandas `groupby` version and can say how it compares
- [ ] This README has a short note on what I built, what I learned, and what confused me
- [ ] [PROGRESS.md](../PROGRESS.md) is updated (date and status)

## How to run

From this folder:

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
python spend.py
```

To use your own export, change `CSV_PATH` in `spend.py` so it points at your file (for example `monzo.csv` in this folder).

## After you finish

Add a short note below.

### What I built

### What I learned

### What confused me
