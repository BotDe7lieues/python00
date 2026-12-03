def ft_count_harvest_iterative():
    days = int(input("Days until harvest: "))
    current_day = 1
    while current_day <= days:
        print("Day", current_day)
        current_day = current_day + 1
    print("Harvest time!")
