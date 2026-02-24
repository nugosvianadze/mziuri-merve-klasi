from abc import ABC, abstractmethod


class Payment:
    def __init__(self, amount: int | float, transaction_date: str):
        self.amount = amount
        self.__transaction_date = transaction_date

    @staticmethod
    def make_payment(amount):
        print(f"Base payment made by : {amount}")

    @property
    def transaction_date(self):
        return self.__transaction_date

class CreditCard(Payment):
    def __init__(self, amount: int | float, transaction_date: str, card_type: str):
        super().__init__(amount, transaction_date)
        self.card_type = card_type

    def __str__(self):
        return f"{self.amount} - {self.transaction_date} - {self.card_type}"

    def make_payment(self, amount):
        super().make_payment(amount)
        print(f'Credit card payment : {amount}')

credit_card = CreditCard(100, "2026-02-11", "mastercard")
print(credit_card)
credit_card.make_payment(50)

print(issubclass(CreditCard, Payment))

class Dog:
    def make_sound(self, distance: int = 0):
        return f"waf waf in {distance} meters"

class Cat:
    def make_sound(self):
        return "meouw"


dog = Dog()
cat = Cat()

def make_animals_sound(animals: list):
    for animal in animals:
        print(animal.make_sound())

make_animals_sound([dog, cat])


class Math:
    def __init__(self, x):
        self.x = x

    def __add__(self, other):
        print("gamovidzaxet mimatebis metodi")
        return self.x + other.x

    def __lt__(self, other):
        return self.x < other.x

math_1 = Math(x=5)
math_2 = Math(x=4)
print(math_1 + math_2)
print(math_1 < math_2)



#### abstraction

class Payment(ABC):
    @abstractmethod
    def make_payment(self, amount, provider):
        pass


# payment = Payment() # cant be initialized

class PayPal(Payment):
    def make_payment(self, amount, provider):
        print(f"payment for paypal : {amount}")

    def withdraw(self):
        pass

paypal = PayPal()
paypal.make_payment(100, "paypal")


class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass

    @abstractmethod
    def stop(self):
        pass


class Car(Vehicle):
    def start(self):
        print("daiqoqa pipia")

    def stop(self):
        print("chakvra mankana")



car = Car()
car_2 = Car()
car_3 = Car()
car_4 = Car()
car.start()