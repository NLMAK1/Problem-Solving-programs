#1    Add Two Numbers
def add_numbers(a, b):
  return a + b


print(add_numbers(5, 7))

#2    Check Even or Odd
def check_even_odd(n):
  return "Even" if n % 2 == 0 else "Odd"


print(check_even_odd(4))

#3    Find the Largest of Three Numbers
def find_largest(a, b, c):
  return max(a, b, c)


print(find_largest(10, 25, 15))

#4    Swap Two Variables Without a Temporary Variable
a, b = 5, 10
a, b = b, a
print(f"a: {a}, b: {b}")

#5    Convert Celsius to Fahrenheit
def celsius_to_fahrenheit(celsius):
  return (celsius * 9 / 5) + 32


print(celsius_to_fahrenheit(25))

#6    Calculate Simple Interest
def simple_interest(principal, rate, time):
  return (principal * rate * time) / 100


print(simple_interest(1000, 5, 2))

#7    Factorial of a Number
def factorial(n):
  result = 1
  for i in range(1, n + 1):
    result *= i
  return result


print(factorial(5))

#8    Check Leap Year
def is_leap_year(year):
  return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)


print(is_leap_year(2024))

#9    Check Prime Number
def is_prime(n):
  if n <= 1:
    return False
  for i in range(2, int(n**0.5) + 1):
    if n % i == 0:
      return False
  return True


print(is_prime(17))

#10   Generate Fibonacci Series
def fibonacci(n):
  sequence = []
  a, b = 0, 1
  for _ in range(n):
    sequence.append(a)
    a, b = b, a + b
  return sequence


print(fibonacci(7))

#11   Reverse a String
def reverse_string(s):
  return s[::-1]


print(reverse_string("hello"))

#12   Check Palindrome String
def is_palindrome(s):
  cleaned = s.lower().replace(" ", "")
  return cleaned == cleaned[::-1]


print(is_palindrome("racecar"))

#13   Count Vowels in a String
def count_vowels(s):
  return sum(1 for char in s.lower() if char in "aeiou")


print(count_vowels("Programming"))

#14   Check Anagram
def are_anagrams(str1, str2):
  return sorted(str1.lower().replace(" ", "")) == sorted(
      str2.lower().replace(" ", "")
  )


print(are_anagrams("listen", "silent"))

#15   Remove Spaces from a String
def remove_spaces(s):
  return s.replace(" ", "")


print(remove_spaces("Hello World Python"))

#16   Find String Length Without len()
def string_length(s):
  count = 0
  for _ in s:
    count += 1
  return count


print(string_length("Python"))

#17     Capitalize the First Letter of Each Word
def capitalize_words(sentence):
  return " ".join(word.capitalize() for word in sentence.split())


print(capitalize_words("python problem solving"))

#18     Sum of Elements in a List
def sum_list(numbers):
  total = 0
  for num in numbers:
    total += num
  return total


print(sum_list([1, 2, 3, 4, 5]))

#19     Find Minimum and Maximum in a List
def find_min_max(numbers):
  if not numbers:
    return None, None
  min_val = max_val = numbers[0]
  for num in numbers[1:]:
    if num < min_val:
      min_val = num
    elif num > max_val:
      max_val = num
  return min_val, max_val


print(find_min_max([4, 1, 9, -2, 7]))

#20     Remove Duplicates from a List
def remove_duplicates(lst):
  return list(dict.fromkeys(lst))


print(remove_duplicates([1, 2, 2, 3, 4, 4, 5]))

#21     Reverse a List
def reverse_list(lst):
  return lst[::-1]


print(reverse_list([10, 20, 30, 40]))

#22 Count Occurrences of an Element
def count_occurrences(lst, target):
  return lst.count(target)


print(count_occurrences([1, 4, 2, 4, 3, 4], 4))

#23     Check if a List is Sorted
def is_sorted(lst):
  return all(lst[i] <= lst[i + 1] for i in range(len(lst) - 1))


print(is_sorted([1, 2, 3, 7, 9]))

#24     Find the Second Largest Number
def second_largest(numbers):
  unique_nums = list(set(numbers))
  if len(unique_nums) < 2:
    return None
  unique_nums.sort()
  return unique_nums[-2]


print(second_largest([10, 20, 4, 45, 99, 99]))

#25     Merge Two Lists
def merge_lists(list1, list2):
  return list1 + list2


print(merge_lists([1, 2, 3], [4, 5, 6]))

#26     Count Character Frequency
def char_frequency(s):
  freq = {}
  for char in s:
    freq[char] = freq.get(char, 0) + 1
  return freq


print(char_frequency("apple"))

#27     Merge Two Dictionaries
def merge_dictionaries(dict1, dict2):
  return {**dict1, **dict2}


print(merge_dictionaries({"a": 1}, {"b": 2}))

#28     Find Common Elements Between Two Lists
def common_elements(list1, list2):
  return list(set(list1) & set(list2))


print(common_elements([1, 2, 3, 4], [3, 4, 5, 6]))

#29     Check Armstrong Number
def is_armstrong(n):
  digits = [int(d) for d in str(n)]
  power = len(digits)
  return sum(d**power for d in digits) == n


print(is_armstrong(153))

#30     Sum of Digits of a Number
def sum_of_digits(n):
  return sum(int(digit) for digit in str(abs(n)))


print(sum_of_digits(12345))