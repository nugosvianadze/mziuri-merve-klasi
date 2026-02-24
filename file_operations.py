# with open("files/my_second_file.txt") as file:
    # content = file.read()
    # print(content)
    # file.seek(0)
    # content_2 = file.read()
    # print(content_2)
    # print(file.readline())
    # print(file.readline())
    # print(file.readlines())

"""
stalini
hitleri
bidzina
saakashvili
"""
# with open("files/my_second_file.txt", "w+") as file:
#     file.write("arvici")
#     file.seek(0)
#     content = file.read()
#     print('!!!!!!!!')
#     print(content)


# with open("files/my_second_file.txt", "r+") as file:
#     print(file.read())
#     file.write("\narcesvici")
#     file.seek(0)
#     print(file.read())

# with open("files/my_second_file.txt", "a+") as file:
#     file.write("\nbolo xazi")
#     file.seek(0)
#     print(file.read())


"""

გამარჯობა, ეს არის ფაილი.
Python-ის ფაილური ოპერაციები ძალიან მარტივია.
"""

# with open("files/example.txt", encoding="utf-8") as file:
#     print(file.read())

# with open("files/created_file.txt", "x") as file:
#     file.write("new")

# with open("files/new_file.txt", "a", encoding='utf-8') as file:
#     file.write("ეს არის ახალი ფაილი, რომელიც Python-მა შექმნა.")
#
# with open("files/example.txt", encoding="utf-8") as file:
#     # print(len(file.readlines()))
#     content = file.read()
#     print(len(content.split()))

# with open("files/source.txt", encoding="utf-8") as file:
#     content = file.read()
#
# with open("files/destination.txt", "w", encoding="utf-8") as file:
#     file.write(content)

# with open("files/example.txt", encoding="utf-8") as file:
#     lines = file.readlines()
#     last_line = lines[-1]
# print(last_line)
# new_line = "ეს არის ახალი ხაზი."
# with open("files/example.txt", encoding="utf-8", mode="a") as file:
#     file.write(f"\n{new_line}")

search_word = "ფაილი"
occurrence = 0
with open("files/example.txt", encoding="utf-8", mode="r") as file:
    content = file.read()
    words = content.split()
    for word in words:
        if search_word in word:
            occurrence += 1

print(occurrence)