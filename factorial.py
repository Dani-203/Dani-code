

classmates = ["Aiden", "Paula", "Ricky", "Sonia", "Dani"]
print("Class list:", len(classmates))

print("Total students:", len(classmates))
print("First:", classmates[0], "Last:", classmates[-1])
print("First three:", classmates[:3])

classmates.sort()
print("sorted:",classmates)

roll_numbers = [1, 2, 3, 4, 5]
directory = dict(zip(roll_numbers, classmates))
print("\nDirectory:", directory)

def find_by_roll(book, roll):
    return book.get(roll,"No Student with that roll number")
roll = int(input("Roll number to look up? "))
print(f"Roll {roll}:", find_by_roll(directory, roll))




teacher = {"name": "Mr. Smith", "subject": "Python", "experience": 5}
print("\nTeacher:", teacher)