grades = {
    "Ishaan": 100,
    "Anika": 77,
    "David": 80,
    "James": 85,
    "Noah": 92
}


total = 0
for score in grades.values():
    total += score
avg = total / len(grades)
print("Class Average: ", avg)


top_scorer = max(grades, key=grades.get)
bottom_scorer = min(grades, key=grades.get)
print("Top score: ", top_scorer)
print("Bottom score: ", bottom_scorer)

name = input("Enter name of student: ")
score = grades.get(name)

if name in grades:
    print(name, "scored", score)
else:
    print("Sorry, this name is not found! Please only enter first name with starting with capital letter, for example, 'Ishaan'")