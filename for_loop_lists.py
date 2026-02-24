"""
1.გაქვს რიცხვების სია. გამოითვალე მხოლოდ ლუწი რიცხვების ჯამი.

2.დაბეჭდეთ სიის ელემენტები შეტრიალებულად.

3.იპოვე სიის მაქსიმალური რიცხვი max() ფუნქციის გარეშე.

4.fruits = ["ვაშლი", "ბანანი", "ჟოლო", "თხილი", "ანანასი"]

დაბეჭდე მხოლოდ იმ ელემენტები, რომელთა ინდექსი ლუწია.

5.  numbers = [2, 5, 7, 1, 10, 4]

შეასრულე სიის ფილტრაცია და შექმენი ახალი სია, რომელშიც იქნება მხოლოდ 5-ზე მეტი რიცხვები.

6.გაქვს სიტყვების სია. დაითვალე თითოეული სიტყვის სიმბოლოების რაოდენობა.
 არ გამოიყენო len() ფუნქცია.

7.იპოვე სიის მაქსიმალური რიცხვი და გაამრავლე სიის ჯამზე.

numbers = [3, 7, 2, 9]

8.words = [“black”, “is”, “bad”]

გაქვს სიტყვების სია. შექმენით ახალი სია მხოლოდ იმ სიტყვებით,
რომელთა სიმბოლოების რაოდენობა 5-ზე მეტია.

9.

numbers = [5, 12, 7, 20, 3, 15]

შექმენი ცარიელი სია big_numbers

1.თუ პირველ სიაში მოცემული რიცხვი 10 ზე მეტია ჩაამატე big_numbers ში.

2.თუ რიცხვი 5  ზე ნაკლებია წაშალე numbers იდან.

დაბეჭდეთ ორივე სია საბოლოოდ.

10.

friends_scores = [["ნიკა", 12], ["ანა", 25], ["გიორგი", 18], ["თამარ", 30], ["ლუკა", 5]]

შექმენით ახალი სია, filtered, ჩაამატე სიაში ის სტუდენტები თავისი ქულებით რომელთა ქულა არის 15 ზე მეტი. შექმენით კიდევ ერთი სია names, მხოლოდ სახელებისთვის, რომელთა ქულა არის 15 ზე მეტი.

დაბეჭდეთ ორივე სია, filtered და names
"""

# 1.
# print(nums[::-1])
# nums.reverse()
# print(nums)
# odds_sum = 0
# for i in range(11):
#     if nums[i] % 2 == 0:
#         odds_sum += nums[i]
#
# print(odds_sum)
#2.
# for i in range(len(nums) - 1, -1, -1):
#     print(nums[i])
nums = [2, 23, 55, 12, 56, 89, 100, 22, 0, 5, 4]
#3. max number
# max_number = nums[0]
# for num in nums:
#     if num > max_number:
#         print("max number found", num)
#         max_number = num
#
# print(max_number)

fruits = ["ვაშლი", "ბანანი", "ჟოლო", "თხილი", "ანანასი"]
# # 4.
# for i in range(len(fruits)):
#     if i % 2 == 0:
#         print(fruits[i])

# for i, fruit in enumerate(fruits):
#     if i % 2 == 0:
#         print(fruit)

numbers = [2, 5, 7, 1, 10, 4]
# numbers_more_than_five = [num for num in numbers if num > 5]
# print(numbers_more_than_five)
# for num in numbers:
#     if num > 5:
#         numbers_more_than_five.append(num)
# print(numbers_more_than_five)
# numbers.sort(reverse=True)
# print(numbers)
# alfabet = ['a', 'cb', 'ca']
# alfabet.sort(reverse=True)
# print(alfabet)

# enumerate
students = ['gela', 'jaba']
# for student in students:
#     print(student)
#
# for i in range(len(students)):
#     print(i, students[i])

# print(list(enumerate(students)))
#     (0,   'gela')
#     (1, 'jaba')
# for (ind, student) in enumerate(students):
#     print(ind, student)


# del keyword
# nums_1 = [1, 2, 3]
# x = 5
# del x
# del nums_1[0]
# print(nums_1)

# 6.
# words = ['black', 'is', 'bad']
# for word in words:
#     len_count = 0
#     for char in word:
#         len_count += 1
#     print(word, 'is', 'zoma aris', len_count)


# 7
# numbers_1 = [2, 23, 55, 12, 56, 89, 100, 22, 0, 5, 4]
# max_number = numbers_1[0]
# for num in numbers_1:
#     if num > max_number:
#         max_number = num
# sum_nums = 0
# for num in numbers_1:
#     sum_nums += num
# print(sum_nums * max_number)

# 8.
words = ['black', 'is', 'bad']
# filtered_words = [word for word in words if len(word) > 3]
# print(filtered_words)

#9.
numbers_2 = [5, 12, 7, 20, 3, 15]
new_list = []

# print(numbers_2, new_list)
# for num in numbers_2:
#     if num > 10:
#         new_list.append(num)
#     if num < 5:
#         numbers_2.remove(num)
# print(numbers_2, new_list)
