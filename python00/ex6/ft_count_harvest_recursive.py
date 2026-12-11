def ft_count_harvest_recursive() -> None:
    days = int(input("Days until harvest: "))
    helper(1, days)


def helper(day: int, total: int) -> None:
    if day > total:
        print("Harvest time!")
    else:
        print(f"Day {day}")
        helper(day+1, total)
