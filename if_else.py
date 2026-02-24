x = 55
y = x
# print(id(x), id(y))
# print(True is not True)

# nums = '12345'
# num = input('shemoikvanet ricxvi : ')
# if num in nums:
#     print(num, 'aris', nums, 'shi')
# else:
#     print('shemokvanili ricxvi ar aris siashi')

x, y, z = 5, 2, 1

# if x > y:
#     print('x metia y ze')
# elif x < y and x < z:
#     n = 5
#     m = 4
#     if n * 2 < m**3:
#         print("WOW")
#     print('x naklebia y ze da x udris z-s')
# elif x == y or z < x:
#     print('x udris y s da z metia x ze')
# else:
#     print('arcerti piroba ar dakmayofilda')

# car = input('shemoikvanet mankanis modeli : ')
# print('toyota') if car == 'toyota' else print('elektromobili') if car == 'tesla' else print('nichevo')


# amocanebi :


"""
# 1. სთხოვეთ მომხმარებელს შეიყვანოს მიმდინარე ტემპერატურა ცელსიუსში.
გამოიყენეთ if პირობა ტემპერატურის შესამოწმებლად:
- თუ ტემპერატურა 30.5 გრადუსზე მეტი ან ტოლია, დაბეჭდეთ "ცხელი დღეა!"
- თუ ტემპერატურა 22.4-დან 29.7 გრადუსამდეა (მათ შორის), დაბეჭდეთ "ამინდი
სასიამოვნოა".
- თუ ტემპერატურა 20 გრადუსზე ნაკლებია, დაბეჭდეთ "ცოტა ცივა".
"""
#
# celsius = float(input("shemoikvane temperatura celsiushi >> : "))
# non_real_celsius = 50.0
#
# if 30.5 <= celsius < non_real_celsius:
#     print("cxeli dghea!!!!!!!")
# elif 22.4 < celsius < 29.7:
#     print('amindi sasiamovnoa')
# elif 20 >= celsius > 15:
#     print('grili amindia')
# elif 15 >= celsius >= 0:
#     print('civa')
# else:
#     print('ararealuri ricxvi')

"""
# 3. სთხოვეთ მომხმარებელს შეიყვანოს 2 მთელი რიცხვი(2 ცვლადი, input()), გამოითვალეთ ამ მთელ
რიცხვებს შორის სხვაობა და დაადგინეთ ეს სხვაობის რიცხვი ლუწი არის თუ კენტი
"""
# n = int(input("pirveli ricxvi n : "))
# num_2 = int(input("meore ricxvi : "))
# diff = n - num_2
#
# if diff % 2 == 0:
#     print('luwiaa sxvaoba')
# else:
#     print('ricxvi kentia')

# 2. თქვენ დავალებული გაქვთ შეადგინოთ მარტივი კლასის შემმოწმებელი
"""პროგრამა.
სთხოვეთ მომხმარებელს შეიყვანოს თავისი გამოცდის ქულა და შემდეგ დაადგინოს
მათი შეფასება. 0-100
გამოიყენეთ შემდეგი შეფასების სკალა:
- 90 ან მეტი: A
- 80-დან 89-მდე: B
- 70-დან 79-მდე: C
- 60-დან 69-მდე: D
- 60-ზე ქვემოთ: F | მაგალითად თუ შეიყვანა რიცხვი 74, დაუწერს : თქვენი ქულაა C"""

grade = int(input("sheikvane gamocdis qula : "))

if 100 >= grade >= 90:
    print("A")
elif 89 >= grade >= 80:
    print('B')
elif 79 >= grade >= 70:
    print("C")
elif 69 >= grade >= 60:
    print("D")
elif 59 >= grade >= 50:
    print("F")
elif 50 > grade > 0:
    print("FAILED")
else:
    print('araswori qula')