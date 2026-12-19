import argparse
from fractions import Fraction


def positive_amount(value: str) -> Fraction:
    try:
        amount = Fraction(value.replace(",", "."))
    except (ValueError, ZeroDivisionError) as error:
        raise argparse.ArgumentTypeError(f"Некорректное количество: {value!r}") from error
    if amount <= 0:
        raise argparse.ArgumentTypeError("Количество должно быть больше нуля.")
    return amount


def main() -> None:
    parser = argparse.ArgumentParser(description="Пересчёт ингредиентов на другое число порций.")
    parser.add_argument("original", type=positive_amount, help="Исходное число порций")
    parser.add_argument("target", type=positive_amount, help="Новое число порций")
    parser.add_argument("ingredients", nargs="+", metavar='"ИМЯ=КОЛИЧЕСТВО"')
    args = parser.parse_args()

    factor = args.target / args.original
    scaled = []
    for ingredient in args.ingredients:
        label, separator, amount = ingredient.partition("=")
        if not separator or not label.strip():
            parser.error(f"Укажите ингредиент в формате ИМЯ=КОЛИЧЕСТВО: {ingredient!r}")
        try:
            scaled.append((label.strip(), positive_amount(amount) * factor))
        except argparse.ArgumentTypeError as error:
            parser.error(str(error))

    for label, amount in scaled:
        print(f"{label}: {amount}")


if __name__ == "__main__":
    main()
