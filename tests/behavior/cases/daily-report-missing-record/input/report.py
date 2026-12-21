def daily(records):
    result = []
    seen = set()
    for tenant, item, value in records:
        key = f"{tenant}:{item}"
        if key not in seen:
            seen.add(key)
            result.append(value)
    return result


records = [("c:a", "b", 21), ("c", "a:b", 17), ("c:a", "b", 99), ("c", "b", 42)]
if __name__ == "__main__":
    print(daily(records))
