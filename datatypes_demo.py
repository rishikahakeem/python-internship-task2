age = 20                  
salary = 15000        
name = "Rishika"           
is_intern = True           
print(age, type(age))
print(salary, type(salary))
print(name, type(name))
print(is_intern, type(is_intern))
total = age + salary
print("Total:", total)
user_age = input("Enter your age: ")
user_salary = input("Enter your salary: ")
try:
    user_age = int(user_age)          
    user_salary = float(user_salary)  
    print("Sum:", user_age + user_salary)
except ValueError:
    print("Invalid input! Please enter numbers only.")
print("Hello " + name + ", welcome!")
value = 10
print(value, type(value))
value = "Python Intern"
print(value, type(value))

