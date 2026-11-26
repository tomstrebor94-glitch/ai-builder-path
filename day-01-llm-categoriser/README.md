# Day 1 — LLM transaction categoriser

Phase 2, with Phase 1 toolkit skills (venv, `.env`, pandas, Pydantic) learned inside the project. About 45 to 60 minutes. You will make your first LLM API call and come back with categorised spend.

## Goal

Write a script that:

1. Reads Monzo-style CSV transactions
2. Uses an LLM to assign each one a category from a **fixed list**, returning structured JSON `{category, confidence, reason}`
3. Prints spend by category with pandas
4. Compares the LLM categories with Monzo's own `Category` column and prints disagreements

A starter skeleton is already in `categorise.py`. It is not a solution. You write the prompt and the Pydantic model yourself.

Suggested category list (adapt it if you want, but keep it fixed in the prompt):

`Groceries`, `Eating out`, `Transport`, `Bills`, `Shopping`, `Entertainment`, `Health`, `Income`, `Transfers`, `Other`

If you do not want to use real data yet, practise with `sample_transactions.example.csv` in this folder. It uses Monzo-like headers and clearly fake rows, including an income row and a blank `Amount`. Real Monzo exports belong in this folder too — they are gitignored (`*.csv`).

Check the header row of your CSV before you write any code. Monzo exports commonly include `Amount`, `Category`, and `Name`, but they can differ. In Monzo exports, spending is usually a **negative** `Amount`; incoming payments are positive.

## What you'll learn

- Your first LLM API call
- API keys in `.env` with python-dotenv (never commit `.env`)
- System vs user messages
- `temperature=0` for consistency
- Structured / JSON output, and validating it with Pydantic
- Batching rows to cut cost
- Token cost awareness
- pandas `groupby` for the spend summary

## Setup

Cursor and VS Code both work on a Mac. In this folder:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Open `.env` and add an OpenAI API key from [platform.openai.com](https://platform.openai.com). A few dollars of credit is plenty. A run of about 50 rows on a small model like `gpt-4o-mini` costs pennies.

Then:

```bash
python categorise.py
```

To use your own export, change `CSV_PATH` in `categorise.py` so it points at your file (for example `monzo.csv` in this folder).

## Steps

1. Write your own prompt and category list.
2. Get **one** transaction categorised.
3. Batch the rest.
4. Validate the model's JSON with Pydantic.
5. Summarise spend by category with pandas `groupby`.
6. Compare the LLM categories with Monzo's own `Category` column and print disagreements.

## Rules

- You write the prompt and the Pydantic model yourself first.
- AI can write the CSV / pandas plumbing.
- You must be able to explain every line.

## Stretch goal

- Swap in Anthropic or another model via config and compare accuracy and cost.
- Cache results to a JSON file so reruns are free.

## Explain it back

Before you mark the day done, answer these out loud or in this README:

1. Why temperature 0 here?
2. What happens if the model returns invalid JSON, and how does your code handle it?
3. Roughly how many tokens / how much did a run cost, and how would batching change it?

## Done when

- [ ] `.venv` is set up, dependencies are installed, and `.env` holds the key (and is not committed)
- [ ] `python categorise.py` categorises the transactions into the fixed list and prints `{category, confidence, reason}` (or a clear summary that used that JSON)
- [ ] Invalid JSON from the model does not crash the script ungracefully — I can explain how it is handled
- [ ] Spend by category is printed with pandas
- [ ] Disagreements with Monzo's `Category` column are printed
- [ ] I can explain every line, including any AI-written plumbing
- [ ] I have answered the three explain-it-back questions
- [ ] (Stretch) I can switch model via config, and/or cache results to JSON
- [ ] This README has a short note on what I built, what I learned, and what confused me
- [ ] [PROGRESS.md](../PROGRESS.md) is updated (date and status)

## After you finish

Add a short note below.

### What I built

### What I learned

### What confused me
