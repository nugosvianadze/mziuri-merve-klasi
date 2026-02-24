from pprint import pprint


def add(a: int, b: int) -> int:
    return a + b

# print(add(1, 5))

def count_words(sentence: str) -> int:
    words = sentence.split()
    print(words)
    return len(words)

# print(count_words("ფაილები- მეორე ლექცია"
#                   " დაწერილი კოდი"))

# add = lambda a, b: a + b
# print(add(1, 2))


"""
1. საშუალო ასაკის გამოთვლა
პირობა:
დაწერეთ პროგრამა, რომელიც ფუნქციების გამოყენებით ასრულებს შემდეგ
დავალებებს:
1. კითხულობს ფაილს (ages.txt), სადაც თითოეული ხაზი შეიცავს ადამიანის
სახელს და ასაკს.
2. გამოთვლის ადამიანების საშუალო ასაკს.
3. ფაილში ჩაწერს შედეგს (average_age.txt).
ფაილის შინაარსი (ages.txt):
გიორგი, 25
თამარი, 30
ნინო, 22
ალექსი, 40
შემოთავაზებული ფუნქციები:
• read_file(filename) - ფაილის წაკითხვა და მონაცემების დაბრუნება.
• calculate_average(data) - საშუალო ასაკის გამოთვლა.
• write_average(filename, average) - საშუალო ასაკის ჩაწერა ახალ
ფაილში.
"""

def read_file(filename: str) -> str:
    with open(filename, "r", encoding="utf-8") as file:
        content = file.read()
    return content

ages_data = read_file("files/ages.txt")

def calculate_avg(data: str) -> float:
    lines = data.splitlines()
    ages = []
    for line in lines:
        ages.append(int(line.split(", ")[-1]))
    return sum(ages) / len(ages)

print(calculate_avg(ages_data))


"""
2. ტექსტის ანალიზი
პირობა:
დაწერეთ პროგრამა, რომელიც:
1. წაიკითხავს ტექსტს ფაილიდან (text.txt).
2. იპოვის სიტყვების და წინადადებების რაოდენობას.
3. დაადგენს ტექსტში ყველაზე ხშირად გამოყენებულ სიტყვას.
4. შედეგებს ჩაწერს ახალ ფაილში (text_analysis.txt).
ფაილის შინაარსი (text.txt):
ეს არის ტესტური ტექსტი. ეს ტექსტი მოიცავს რამდენიმე
წინადადებას.
ეს ტექსტი შექმნილია ტექსტის ანალიზისთვის.
ანალიზი მნიშვნელოვანია პროგრამირების სწავლაში.
შემოთავაზებული ფუნქციები:
• read_text(filename) - ტექსტის წაკითხვა ფაილიდან.
• analyze_text(text) - სიტყვების, წინადადებების და ხშირად
გამოყენებული სიტყვის პოვნა.
• write_analysis(filename, results) - შედეგების ჩაწერა ახალ
ფაილში.
"""


def analyze_text(text: str) -> tuple[int, int, str]:
    words_count = len(text.split())
    sentences_count = len(text.split("."))
    words = text.lower().split()
    words_data = {}

    for word in words:
        word_count = words.count(word)
        if word not in words_data:
            words_data[word] = word_count
    max_value = 0
    top_word = ""
    for word, count in words_data.items():
        if count > max_value:
            max_value = count
            top_word = word

    return words_count, sentences_count, top_word

print(analyze_text(read_file("files/text.txt")))

"""
უნიკალური სიტყვების სიახლის შექმნა
პირობა:
დაწერეთ პროგრამა, რომელიც:
1. ფაილიდან (text.txt) წაიკითხავს ტექსტს.
2. პოულობს ტექსტში ყველა უნიკალურ სიტყვას.
3. უნიკალურ სიტყვებს ჩაწერს ახალ ფაილში (unique_words.txt).
ფაილის შინაარსი (text.txt):
ეს არის უნიკალური ტექსტი. ეს ტექსტი შეიცავს უნიკალურ
სიტყვებს.
სიტყვები უნდა დალაგდეს უნიკალურ სიაში.
შემოთავაზებული ფუნქციები:
• read_text(filename) - ტექსტის წაკითხვა.
• find_unique_words(text) - უნიკალური სიტყვების პოვნა.
• write_unique_words(filename, words) - უნიკალური სიტყვების
ჩაწერა ფაილში.
"""
def find_unique_words(text: str) -> list[str]:
    words = text.split()
    unique_words = []
    for word in words:
        if words.count(word.strip(".").strip(",")) == 1:
            unique_words.append(word + "\n")

    return unique_words

unq_words = find_unique_words(read_file("files/text.txt"))

def write_unique_words(filename: str, words: list):
    with open(filename, "w") as file:
        file.writelines(words)
        print(f'file successfuly created and words added')

write_unique_words("unique_words.txt", unq_words)