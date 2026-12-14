"""Sample expense tracker intentionally containing code-review issues."""

import csv


def load_expenses(path):
    data = []
    with open(path) as file:
        reader = csv.reader(file)
        next(reader)
        for row in reader:
            data.append(row)
    return data


def totals_by_category(rows):
    results = {}
    for row in rows:
        category = row[1]
        amount = float(row[2])
        if category not in results:
            results[category] = 0
        results[category] += amount
    return results


def find_expensive(rows, limit):
    items = []
    for row in rows:
        if float(row[2]) > limit:
            items.append(row)
    return items


def report(path):
    rows = load_expenses(path)
    totals = totals_by_category(rows)
    print("Categories:")
    for key in totals:
        print(key, totals[key])
    print("Expenses above 100:")
    for row in find_expensive(rows, 100):
        print(row)
