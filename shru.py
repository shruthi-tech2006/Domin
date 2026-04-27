def climb_stairs(n):
    if n <= 1:
        return 1

    first = 1
    second = 1

    for i in range(2, n + 1):
        third = first + second
        first = second
        second = third

    return second


# Take input from user
n = int(input("Enter number of stairs: "))

ways = climb_stairs(n)

print("Number of distinct ways to climb", n, "stairs is:", ways)