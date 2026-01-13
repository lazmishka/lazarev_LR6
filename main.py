from purchase_analyzer import (
    read_purchases,
    count_errors,
    write_report
)


def main():
    with open("purchases.txt", encoding="utf-8") as file:

        lines = file.readlines()
        purchases = read_purchases(lines)
        errors = count_errors(lines)

    with open("report.txt", "w", encoding="utf-8") as out:
        write_report(purchases, errors, out)

    print("report.txt создан")


if __name__ == "__main__":
    main()
