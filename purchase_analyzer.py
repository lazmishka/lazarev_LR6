from io import TextIOWrapper
from pathlib import Path


def parse_line(line: str) -> dict | None:
    line = line.strip()
    if not line:
        return None

    fields = [f.strip() for f in line.split(";")]
    if len(fields) != 5:
        return None

    date, category, name, price_s, qty_s = fields

    try:
        price = float(price_s)
        qty_float = float(qty_s)
        if not qty_float.is_integer():
            return None
        qty = int(qty_float)
    except Exception:
        return None

    if price < 0 or qty < 0:
        return None
    return {
        "date": date,
        "category": category,
        "name": name,
        "price": price,
        "qty": qty
    }


def read_purchases(path: list[str]) -> list[dict]:
    purchases: list[dict] = []
    for line in path:
        purchase = parse_line(line)
        if purchase:
            purchases.append(purchase)
    return purchases


def count_errors(path: list[str]) -> int:
    errors_lines = 0

    for line in path:
        if parse_line(line) is None:
            errors_lines += 1
    return errors_lines


def total_spent(purchases: list[dict]) -> float:
    total = 0
    for purchase in purchases:
        total += purchase["price"] * purchase["qty"]
    return total


def spent_by_category(purchases: list[dict]) -> dict:
    by_category = {}
    for purchase in purchases:
        s = purchase["price"] * purchase["qty"]
        by_category[purchase["category"]] = by_category.get(purchase["category"], 0) + s
    return by_category


def top_n_expensive(purchases: list[dict], n=3) -> list[dict]:
    top = []
    total = 0
    for purchase in purchases:
        total = purchase["price"] * purchase["qty"]
        item = dict(purchase)
        item["total"] = total
        top.append(item)
    top.sort(key=lambda x: x["total"], reverse=True)
    return top[:n]


def write_report(purchases, errors_lines, out_file: TextIOWrapper):
    out_file.write(f"Валидных строк: {len(purchases)}\n")
    out_file.write(f"Ошибок: {errors_lines}\n\n")

    total = total_spent(purchases)
    out_file.write(f"Общая сумма: {total:.2f}\n\n")

    out_file.write("По категориям:\n")
    categories = spent_by_category(purchases)
    for category, val in sorted(categories.items(), key=lambda x: x[1], reverse=True):
        out_file.write(f"  - {category}: {val:.2f}\n")

    out_file.write("\nТоп покупок:\n")
    for i, purchase in enumerate(top_n_expensive(purchases, 3), 1):
        amt = purchase["price"] * purchase["qty"]
        out_file.write(f"{i}. {purchase['name']} | {purchase['category']} | {amt:.2f}\n")
