def ft_count_harvest_recursive() -> None:
    def count(day: int, last: int) -> None:
        if day > last:
            return
        print(f"Day {day}")
        count(day + 1, last)

    days = int(input("Days until harvest: "))
    count(1, days)
    print("Harvest time!")
