class Person:
    has_skin = True
    def __init__(self, first_name: str, last_name: str,
                 age: int, weight: float, id: int, addresses: list[str] = None):
        print('iqmneba obiekti')
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.weight = weight
        self.__id = id

        if addresses is None:
            self.addresses = []
        else:
            self.addresses = addresses

    def add_address(self, address: str):
        self.addresses.append(address)


    @property
    def full_name(self) -> str:
        full_name = self.first_name + " " + self.last_name
        return full_name

    @property
    def my_id(self) -> int:
        print("getter")
        return self.__id

    @my_id.setter
    def my_id(self, new_id: int):
        print("Setter")
        self.__id = new_id

    def remove_address_by_match(self, word: str):
        for address in self.addresses.copy():
            print(address)
            if word in address:
                print(f"found {address}")
                self.addresses.remove(address)




merabi = Person("Merabi", "Merabishvili", 46, 86, 123456)

# print(merabi.weight)
merabi.weight = 90
# print(merabi.weight)
print(merabi.my_id)
merabi.my_id = 43001231231
print(merabi.my_id)
# print(type(merabi))
# print(merabi.has_skin)
#
# del merabi
# print(merabi)

charlie_kirk = Person("Charlie", "Kirk", 45, 75, 4123321132)
print(charlie_kirk.addresses)
charlie_kirk.add_address("Xashuri")
charlie_kirk.add_address("Kareli")
charlie_kirk.add_address("Gori")
print(charlie_kirk.addresses)
charlie_kirk.remove_address_by_match("Xash")
print(charlie_kirk.addresses)