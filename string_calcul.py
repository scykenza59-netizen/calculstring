def add(numbers: str) -> int:
    if numbers == "":
        return 0
    if "," in numbers:
        parts = [p.strip() for p in numbers.split(",") if p.strip() != ""]
        return sum(int(p) for p in parts)
    return int(numbers)
