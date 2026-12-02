def isin_is_valid(isin: str) -> bool:
    isin = isin.strip().upper()
    if len(isin) != 12 or not isin[:2].isalpha() or not isin[2:11].isalnum() or not isin[11].isdigit():
        return False
    digits = "".join(str(int(c, 36)) for c in isin)
    total = 0
    for i, ch in enumerate(reversed(digits)):
        d = int(ch)
        if i % 2 == 1:
            d *= 2
            if d > 9:
                d -= 9
        total += d
    return total % 10 == 0

if __name__ == "__main__":
    for s in ["US0378331005", "LU2128008567", "US0378331004"]:
        print(s, isin_is_valid(s))