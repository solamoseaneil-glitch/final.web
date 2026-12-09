def display_numbers(count, start):
    for number in range(count):
        print(number + start)


limit = 4

for value in range(1, limit):
    display_numbers(limit, value)
