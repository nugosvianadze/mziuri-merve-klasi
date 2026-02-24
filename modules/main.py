from math import pi, sqrt, floor
from random import random, randint, randrange, choice

#
# print(pi)
# print(sqrt(16))
# names = ["jemali", "merabi", "tamazi"]

# print(random())
# print(randint(5, 55))
# print(randrange(0, 10))
# print(choice(names))


"""
0.0 – 0.49	No reward
0.5 – 0.69	+10 balance
0.7 – 0.84	+20 balance
0.85 – 0.94	+1 extra spin
0.95 – 1.0	+50 balance


შექმენი პითონის პროგრამა რომელიც random ბიბლიოთეკის
 გამოყენებით შექმნის გასართობ თამაშს(spinning) რომელიც 
 ანიჭებს მომხმარებელს 5 დატრიალების უფლებას და ბალანსზე 0-ს. 
 ყოველ დატრიალების დროს რენდომ რიცხვი უნდა გენერირდებოდეს 
 და შესაბამისი პირობის დაკმაყოფილებით უნდა მიიღო ჯილდო(ან არ).
პროგრამამ უნდა დაატრიალოს იმდენჯერ სანამ spin_count არ მიაღწევს 0-ს.
"""


spin_count = 5
balance = 0

# while spin_count > 0:
#     question = input('tu gsurs datrialeba dawere yes :')
#     if question == "yes":
#
#         x = random()
#         if 0.0 < x < 0.49:
#             print('no reward')
#         elif 0.5 < x < 0.69:
#             balance += 10
#             print('shen moige 10 lari')
#         elif 0.7 < x < 0.84:
#             balance += 20
#             print('shen moige 20 lari')
#         elif 0.85 < x < 0.94:
#             spin_count += 1
#             print('shen moige +1 spin')
#         else:
#             balance += 50
#             print('JACKPOTTTTTTTTTT...')
#         spin_count -= 1
#         print(f"balance : {balance}")
#
#     else:
#         print(f"balance : {balance}")
#         break

# print(5 + "4") TypeError

# print( syntax error
# my_list = [

# some_list = [1, 2, 3]
# print(some_list[5]) IndexError

# print(float("asdasd")) Value Error


# print(5 / 0) Zero Division Error

# print(first_name)  Name Error


def division(a: int, b: int) -> float:
    return a / b

try:
    # print(division(2, 0))
    # print(int("1asdasdsadsad"))
    # print(first_name)
    print(1)
except ZeroDivisionError as error:
    print(error)
except ValueError as error:
    print("value error ", error)
except NameError:
    print("name error")
else:
    print("No error")
finally:
    print("end of the try except statement")



def avg(numbers: list) -> float:

    assert len(numbers) != 0, "This is empty list, program fails"

    return sum(numbers) / len(numbers)

print(avg([]))
# try:
#     print(avg([]))
# except AssertionError as e:
#     print(e)