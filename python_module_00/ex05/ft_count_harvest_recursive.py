def ft_count_harvest_recursive():
    days = int(input("Days until harvest: "))
    i = 1
    def ft_recursion(current: int, days: int):
        if current <= days:
            print("Day", current)
            ft_recursion(current + 1, days)
    ft_recursion(i, days)
    print("Harvest time!")