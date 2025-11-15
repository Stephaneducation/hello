def sum_even_numbers(numbers):
    even_numbers = [n for n in numbers if n % 2 == 0]
    return sum(even_numbers)

print(sum_even_numbers([1, 2, 3, 4, 5, 6]))