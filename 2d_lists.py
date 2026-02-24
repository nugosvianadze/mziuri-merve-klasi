# one_d_list = [1, 2, 3, 4, 5]
#
# two_d_list = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]
# two_d_list[0][1] = 0
# print(two_d_list)
#
# some_list = [1, 2, 3]
# print(some_list * 3)
#
# some_test_list = []
# for r in range(3):
#     t_list = []
#     for c in range(3):
#         t_list.append(c)
#     some_test_list.append(t_list)
# # print(some_test_list)
# # some_test_list[1][1] = 3
# # print(some_test_list)
#
# second_list = [[1, 2, 3]] * 3
# for l in second_list:
#     print('id of ', l, id(l))
# print(second_list)
# second_list[0][2] = 4
# print(second_list)

"""
Calculate the sum of each row.
Calculate the sum of each column.
Replace all negative numbers in a 2D list with 0.
Check if a given number exists in the 2D list.
Count how many times a given value appears.
Find the maximum and minimum elements in the matrix.
Find the position (row, column) of the first occurrence of a given number.
Check if all elements in the 2D list are unique.
Replace all elements above the main diagonal with 0.
"""

# for row in two_dim_list:
#     row_sum = 0
#     for el in row:
#         row_sum += el
#     print(f'row {row} - sum {row_sum}')
#
#
# for row_ind in range(len(two_dim_list)):
#     col_sum = 0
#     for col_ind in range(len(two_dim_list[row_ind])):
#         col_sum += two_dim_list[col_ind][row_ind]
#     print(col_sum)
#
# for row_ind in range(len(two_dim_list)):
#     for col_ind in range(len(two_dim_list[row_ind])):
#         if two_dim_list[row_ind][col_ind] < 0:
#             two_dim_list[row_ind][col_ind] = 0
#
# print(two_dim_list)
#
# number_to_search = int(input("enter a number to search in two d list : "))
# number_total = 0
#
# for row_ind in range(len(two_dim_list)):
#     for col_ind in range(len(two_dim_list[row_ind])):
#         if number_to_search == two_dim_list[row_ind][col_ind]:
#             number_total += 1
#             print(f'{number_to_search} moidzebna : row {row_ind + 1}, column : {col_ind + 1}')
#
#
# print(f'{number_to_search} ganmeroda {number_total}-jer')

# max_number, min_number = two_dim_list[0][0], two_dim_list[0][0]
#
# for row_ind in range(len(two_dim_list)):
#     for col_ind in range(len(two_dim_list[row_ind])):
#         if max_number < two_dim_list[row_ind][col_ind]:
#             max_number = two_dim_list[row_ind][col_ind]
#
#         if min_number > two_dim_list[row_ind][col_ind]:
#             min_number = two_dim_list[row_ind][col_ind]

# print(max_number, min_number)


# is_all_unique = True
# for row_ind in range(len(two_dim_list)):
#     for col_ind in range(len(two_dim_list[row_ind])):
#         num = two_dim_list[row_ind][col_ind]
#         for row_ind_2 in range(len(two_dim_list)):
#             for col_ind_2 in range(len(two_dim_list[row_ind])):
#                 if row_ind_2 != row_ind and col_ind != col_ind_2 and num == two_dim_list[row_ind_2][col_ind_2]:
#                     is_all_unique = False
#                     print(num, "ganmeorda")
#
# if not is_all_unique:
#     print("zogi ricxvi ganmeorda")
# else:
#     print("kvela ricxvi unikaluria")
#
# two_dim_list = [
#     [1, -2, 3, 8],
#     [4, 1, -6, 9],
#     [-7, 8, 9, 5],
#     [6, 7, 4, 3]
# ]
#
# for row_d in range(len(two_dim_list)):
#     for col_m in range(len(two_dim_list[row_d])):
#         if row_d < col_m:
#             two_dim_list[row_d][col_m] = 0
# print(two_dim_list)


"""
strings, methods
"""
my_str = "'123'"
my_second_str = "for row_d in range(len(two_dim_list)):" \
                "or col_m in range(len(two_dim_list[row_d])):" \
                "if row_d < col_m:"
fourth_str = (
        "for row_d in range(len(two_dim_list)):"
        "or col_m in range(len(two_dim_list[row_d])):"
        "if row_d < col_m:"
              )
my_third_str = """
# for row_d in range(len(two_dim_list)):
#     for col_m in range(len(two_dim_list[row_d])):
#         if row_d < col_m:
#             two_dim_list[row_d][col_m] = 0
# print(two_dim_list)
"""

# o = "123"
# n = "456"
# st = "123" "456"
# another = o + n
# print(st)
#
# first_name = input("sheikvane saxeli: ")
# statement = f"chemi saxelia {first_name}"
# statement_2 = "chemi saxelia {}".format(first_name)
# statement_3 = "chemi saxelia %s" % first_name
# print(statement)
#
# new_str = statement.replace("chemi saxelia ", "My Name Is ")
# print(new_str)

my_tuple = ("John", "Peter", "Vicky")

my_new_str = "niggeria".join(my_tuple)
print(my_new_str)
splitted_list = my_new_str.split("niggeria")
print(splitted_list)

sentence = ('Searches the string for a specified value'
            ' and returns the last position of where it was found')

words = sentence.split(" ")
print(words, len(words))
