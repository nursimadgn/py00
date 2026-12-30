def ft_count_harvest_iterative() -> None:
    remining_days = int(input("Days until harvest: "))
    for remining_days in range(1, remining_days + 1):
        print(f"Day {remining_days}")
    print("Harvest time!")
