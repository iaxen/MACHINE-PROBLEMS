from decimal import Decimal, getcontext, ROUND_HALF_UP
import re

getcontext().prec = 200  # high internal precision


def parse_sequence_input(text: str):
    text = text.strip()
    if not text:
        return []

    result = set()
    parts = [p.strip() for p in text.split(",") if p.strip()]

    for part in parts:
        if re.fullmatch(r"\d+\s*-\s*\d+", part):
            a_str, b_str = re.split(r"\s*-\s*", part)
            a, b = int(a_str), int(b_str)
            lo, hi = min(a, b), max(a, b)
            for n in range(lo, hi + 1):
                result.add(n)
        elif re.fullmatch(r"\d+", part):
            result.add(int(part))
        else:
            raise ValueError(f"Invalid token: '{part}'")

    return sorted(result)


def fmt2(x: Decimal) -> str:
    return f"{x:.2f}"


def round_decimal_to_int(x: Decimal) -> int:
    return int(x.to_integral_value(rounding=ROUND_HALF_UP))


def fibonacci_with_user_formula_verbose(n: int):
    root_five = Decimal(5).sqrt()

    # Your formula parts:
    # F_n = ((1 + sqrt(5))^n - (1 - sqrt(5))^n) / (2^n * sqrt(5))
    plus_base = Decimal(1) + root_five
    minus_base = Decimal(1) - root_five
    two_pow_n = Decimal(2) ** n

    plus_term = plus_base ** n
    minus_term = minus_base ** n
    numerator = plus_term - minus_term
    denominator = two_pow_n * root_five

    raw_value = numerator / denominator
    fibonacci_n = round_decimal_to_int(raw_value)

    print(f"\n--- n = {n} ---")
    print("Using your formula:")
    print("F(n) = ((1 + sqrt(5))^n - (1 - sqrt(5))^n) / (2^n * sqrt(5))")
    print()
    print(f"sqrt(5) ≈ {fmt2(root_five)}")
    print(f"(1 + sqrt(5)) ≈ {fmt2(plus_base)}")
    print(f"(1 - sqrt(5)) ≈ {fmt2(minus_base)}")
    print(f"2^n = 2^{n} = {two_pow_n}")
    print()
    print(f"F({n}) = (({fmt2(plus_base)})^{n} - ({fmt2(minus_base)})^{n}) / ({two_pow_n} * {fmt2(root_five)})")
    print(f"F({n}) = ({fmt2(plus_term)} - {fmt2(minus_term)}) / {fmt2(denominator)}")
    print(f"F({n}) ≈ {fmt2(raw_value)}")
    print(f"F({n}) = round({fmt2(raw_value)}) = {fibonacci_n}")

    return fibonacci_n


def main():
    print("Enter Fibonacci indices (any length).")
    print("Examples: 0,1,2,5,8   |   1-20   |   0,2,4,10-15")
    user_input = input("Your sequence: ").strip()

    try:
        indices = parse_sequence_input(user_input)
    except ValueError as e:
        print(f"Error: {e}")
        return

    if not indices:
        print("No valid indices provided.")
        return

    print("\nSelected indices:", indices)
    results = {}

    for n in indices:
        results[n] = fibonacci_with_user_formula_verbose(n)

    print("\n=== Final Answers ===")
    for n in indices:
        print(f"F({n}) = {results[n]}")


if __name__ == "__main__":
    main()