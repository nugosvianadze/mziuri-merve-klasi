"""
1.
dev1 = {"Python", "JavaScript", "SQL", "HTML"}
dev2 = {"Python", "Java", "SQL", "C++"}
dev3 = {"Python", "JavaScript", "Go", "SQL"}
dev4 = {"Python", "Ruby", "SQL"}
dev5 = {"Python", "JavaScript", "TypeScript", "SQL"}

# Task 1: Find common skills among all developers
# Task 2: Find skills that at least one developer
has(Unique skills among developers)
# Task 3: Find skills that are unique to each developer


"""
dev1 = {"Python", "JavaScript", "SQL", "HTML"}
dev2 = {"Python", "Java", "SQL", "C++"}
dev3 = {"Python", "JavaScript", "Go", "SQL"}
dev4 = {"Python", "Ruby", "SQL"}
dev5 = {"Python", "JavaScript", "TypeScript", "SQL"}

# common_skills = dev1 & dev2 & dev3 & dev4 & dev5
#
# unique_skills = dev1 | dev2 | dev3 | dev4 | dev5
#
# all_list = [dev1, dev2, dev3, dev4, dev5]
# for dev_ind in range(len(all_list)):
#     unique_devs_skills = set()
#     for skill in all_list[dev_ind]:
#         skill_count = 0
#         for dev in range(len(all_list)):
#             if dev==dev_ind:continue
#             if skill in all_list[dev]:
#                 skill_count += 1
#                 break
#         if skill_count == 0:
#             unique_devs_skills.add(skill)
#     print(unique_devs_skills)


"""
users = {
    "Boria": 17,
    "Zezva": 25,
    "Mzia": 31,
    "Napoleone": 44,
    "GigaChad": 15,
    "Floyd": 34
}

Group users by age range

output :
{
    "teen": [.....],
    "adult": [.....],
    "middle_age": [....]
}

teen: < 18

adult: 18–40

middle_age: > 40
"""

users = {
    "Boria": 17,
    "Zezva": 25,
    "Mzia": 31,
    "Napoleone": 44,
    "GigaChad": 15,
    "Floyd": 34}

output = {

    "teen": [],
    "adult": [],
    "middle_age": []
}

for user, age in users.items():
    if age < 18 :
        output["teen"].append(user)
    elif 18 < age < 40:
        output["adult"].append(user)
    elif 40 < age < 75:
        output["middle_age"].append(user)

print(output)