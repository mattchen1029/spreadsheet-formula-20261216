"""Write a one-formula spreadsheet guide to /output/entry.txt.

The formula is a Google Sheets QUERY that turns a raw two-column
transaction list into a sorted category summary -- the job people
usually do by hand with filters, subtotals, and copy-paste.
"""

import os

# Verified by hand on the example below:
#   Food 12 + Food 30 = 42, Taxi = 8, Rent = 900,
#   sorted by total descending: Rent, Food, Taxi.
ENTRY = """One Google Sheets formula = a whole summary table

Paste in any empty cell (category in A, amount in B, data from row 2):
=QUERY(A2:B,"select A, sum(B) where A<>'' group by A order by sum(B) desc label A 'Category', sum(B) 'Total'",0)

Input A2:B5          Returns:
Food      12         Category  Total
Taxi       8         Rent      900
Food      30         Food      42
Rent     900         Taxi      8

When to use it: instead of filtering/subtotaling/re-sorting hundreds of expense or sales rows by hand. Append rows; the summary updates itself, biggest first.

Error checklist:
- Missing totals/#VALUE!: amounts stored as text (left-aligned, pasted $/spaces) -- format B as numbers.
- Header becomes a category: start at A2, not A1.
- Category split in two: 'Food' vs 'food ' group separately -- clean A first.
- Blank rows are safe (where A<>'' drops them).
- Sheets only, no Excel QUERY. Some locales use ; outside the quotes; commas inside stay commas.
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
