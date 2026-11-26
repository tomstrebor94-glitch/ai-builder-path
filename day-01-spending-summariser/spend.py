import csv
from pathlib import Path

# Point this at your Monzo export, or keep the sample file to practise.
# Check the header row of your CSV — column names commonly include
# Amount, Category, and Name, but they can differ between exports.
CSV_PATH = Path(__file__).parent / "sample_transactions.example.csv"


def load_transactions(path):
    """Read the CSV and return a list of row dicts.

    Use csv.DictReader. Check the header row so you know the exact
    column names in your file.
    """
    # TODO: open path, read with csv.DictReader, return the rows
    raise NotImplementedError


def total_spend(rows):
    """Return the total amount spent.

    In Monzo exports, spending is usually a negative Amount. Decide
    how you will treat incoming payments (positive amounts). Convert
    Amount with float(). Think about what to do if Amount is blank.
    """
    # TODO: convert Amount with float(), sum spending, handle blank amounts
    raise NotImplementedError


def spend_by_category(rows):
    """Return spend totals keyed by Category, biggest first.

    A dict is a good way to accumulate totals. Then use sorted() with
    a key to order them.
    """
    # TODO: accumulate totals in a dict, return them sorted biggest first
    raise NotImplementedError


def top_merchants(rows, n=5):
    """Return the top n merchants by spend.

    The merchant name is usually in the Name column. Check your header.
    """
    # TODO: accumulate spend per Name, return the top n
    raise NotImplementedError


def main():
    # TODO: load rows from CSV_PATH
    # TODO: print total spend
    # TODO: print spend by category, biggest first
    # TODO: print the top 5 merchants
    raise NotImplementedError


if __name__ == "__main__":
    main()
