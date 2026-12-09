# print("Hello, World!")
def greet():
   print("Hello, welcome to the program!")


def welcome_user(name):
    print(f"Hello, {name}! Welcome to the program!")


age = int(input("Enter your age: "))
has_kcse = input("Have you sat for K.C.S.E? (yes/no): ").lower() =="yes"
min_grade = input("Enter your minimum grade: ").upper()


Is_eligible = age >= 18 
has_qualification = has_kcse and min_grade in ["A", "A-" ,"B+" ,"B", "B-", "C+", "C"]

print(has_kcse)
print(min_grade)
print(f"\nAge Eligible: {Is_eligible}")
print(f" Academic Qualification: {has_qualification}")
print(f"Admitted: {Is_eligible and has_qualification}")   