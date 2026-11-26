"""Day 1 — LLM transaction categoriser (starter skeleton).

Fill in the TODOs yourself. Write the prompt and the Pydantic model;
AI can help with CSV/pandas plumbing, but you must be able to explain
every line.
"""

import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

# Point this at your Monzo export, or keep the sample file to practise.
# Check the header row of your CSV — column names commonly include
# Amount, Category, and Name, but they can differ between exports.
CSV_PATH = Path(__file__).parent / "sample_transactions.example.csv"

load_dotenv()

# The OpenAI client reads OPENAI_API_KEY from the environment
# after load_dotenv() picks it up from .env
client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

# TODO: write your fixed category list
# e.g. Groceries, Eating out, Transport, Bills, Shopping,
# Entertainment, Health, Income, Transfers, Other
CATEGORIES = []


def load_transactions(path):
    """Return a list of row dicts from the CSV.

    Handle blank or missing Amount values so they do not crash later
    pandas summaries.
    """
    # TODO: load the CSV (pandas or the csv module)
    raise NotImplementedError


def build_prompt(rows):
    """Return the messages you will send to the model for this batch.

    Write the prompt yourself. Include the category list. Ask for
    structured JSON per transaction: category, confidence, reason.
    Think about the difference between a system message and a user message.
    """
    # TODO: return a list of {"role": ..., "content": ...} messages
    # Do not let an AI write this prompt for you on the first pass.
    raise NotImplementedError


def categorise_batch(rows):
    """Call the LLM for this batch and return the raw response content.

    Use a small, cheap model (e.g. gpt-4o-mini) and temperature 0
    for consistency. Batching rows in one call cuts cost.
    """
    # TODO: call the OpenAI client with the messages from build_prompt
    # TODO: think about what to do if the model returns invalid JSON
    raise NotImplementedError


def validate(payload):
    """Validate the model's JSON with a Pydantic model you write yourself.

    Each item should have category, confidence, and reason. Reject or
    recover if the JSON is invalid or a category is not in CATEGORIES.
    """
    # TODO: define a Pydantic model and validate the payload
    raise NotImplementedError


def summarise(transactions, labels):
    """Print spend by (LLM) category with pandas groupby.

    In Monzo exports, spending is usually a negative Amount. Then
    compare the LLM categories with the CSV's own Category column
    and print disagreements.
    """
    # TODO: pandas groupby spend by category
    # TODO: print rows where the LLM category disagrees with Monzo
    raise NotImplementedError


def main():
    # TODO: load transactions from CSV_PATH
    # TODO: categorise in batches (try one row first, then the rest)
    # TODO: validate each batch
    # TODO: summarise and print disagreements
    raise NotImplementedError


if __name__ == "__main__":
    main()
