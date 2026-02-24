"""
დაწერე პროგრამა, რომელიც მომხმარებელს საშუალებას მისცემს შეასრულოს მარტივი არითმეტიკული
ოპერაციები (+, -, *, /) და დაბეჭდოს ის. პროგრამა მოთხოვს მომხმარებელს ჩაწეროს ორი
რიცხვი და ოპერაცია. თუ მომხმარებელი შეიყვანს არასწორ ოპერაციას ან აკრძალულ ქმედებას
 (მაგალითად, გაყოფა 0-ზე), პროგრამა დაუბეჭდავს შესაბამის შეტყობინებას და მოითხოვს
  ოპერაციის განმეორებას. პროგრამა მუშაობას შეწყვეტს, როდესაც მომხმარებელი ჩაწერს სიტყვას “exit”.
"""
from wsgiref.util import guess_scheme

# while True:
#     num_1 = float(input("shemoivkane pirveli rircxvi : "))
#     num_2 = float(input("shemoivkane meore rircxvi : "))
#     operator = input("shemoikvane operatori (+, -, *, /) : ")
#
#     if operator == "exit":
#         print('naxvamdis chao')
#         break
#
#     if operator not in "+-/*":
#         print("araswori operatori, scade tavidan")
#         continue
#
#     if operator == "/" and num_2 == 0:
#         print("nulze gakofa ar sheidzleba")
#     elif operator == "/":
#         print("num1 / num2 =", num_1 / num_2)
#     elif operator == "+":
#         print("num1 + num2 =", num_1 + num_2)
#     elif operator == "-":
#         print("num1 - num2 =", num_1 - num_2)
#     else:
#         print("num1 * num2 =", num_1 * num_2)


"""
დაწერეთ პროგრმა while loop ის გამოყენებით,პროგრამა ეკითხება მომხმარებელს შეიყვანოს რაღაც რიცხვი 
და კოდმა უნდა გაარჩიოს ეს რიცხვი დადებითია, უარყოფითი, კენტი თუ ლუწი და შესაბამის 
ცვლადში შეინახოს მისი რაოდენობა
"""

# odd_nums = 0
#
# even_nums = 0
#
# positive_nums = 0
#
# negative_nums = 0
#
# while True:
#     num = input('shemoikvane ricxvi tipis dasadgenad: ')
#     if num == "exit":
#         print('ciao')
#         break
#     num = int(num)
#     if num > 0:
#         positive_nums += 1
#     else:
#         negative_nums += 1
#
#     if num % 2 == 0:
#         even_nums += 1
#     else:
#         odd_nums += 1
#
# print(f'სულ იყო {even_nums} ლუწი რიცხვი')
#
# print(f'სულ იყო {odd_nums} კენტი რიცხვი')
#
# print(f'სულ იყო {positive_nums} დადებითი რიცხვი')
#
# print(f'სულ იყო {negative_nums} უარყოფითი რიცხვი')

"""

"""
# import random
# random_num = random.randint(1, 100)
# attempts_count = 0
#
#
# while attempts_count < 5:
#     guess_num = int(input("gamaicani : "))
#
#     if guess_num == random_num:
#         print('vasha')
#         attempts_count += 1
#         print(f'shen dagchirda {attempts_count} cda')
#         break
#     x = random_num - guess_num
#     if 5 >= x > 0 or -5 <= x < 0:
#         print('cxelaaa')
#     elif random_num > guess_num:
#         print('gamosacnobi ricxvi metia shekvanilze')
#     else:
#         print('gamosacnobi ricxvi naklebia shekvanilze')
#     attempts_count += 1
#     if attempts_count == 5:
#         print("loosers", random_num)

row = 1
while row <= 10:
    col = 1
    while col <= 10:
        print("nig", end=" ")
        col += 1
    print() # გადადი შემდეგ ხაზზე
    row += 1