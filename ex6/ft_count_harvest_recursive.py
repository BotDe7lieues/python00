def ft_count_harvest_recursive():
    days = int(input("Days until harvest: "))

    def _count(current_day):
        if current_day > days:
            print("Harvest time!")
            return
        print("Day", current_day)
        _count(current_day + 1)

    _count(1)
