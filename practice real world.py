
# class Student:
#     def __init__(self, sid, name, age, marks):
#         self.sid = sid
#         self.name = name
#         self.age = age
#         self.marks = marks

#     def display(self):
#         print("ID:", self.sid)
#         print("Name:", self.name)
#         print("Age:", self.age)
#         print("Marks:", self.marks)

# students = []

# def add_student():
#     sid = int(input("Enter ID: "))
#     name = input("Enter Name: ")
#     age = int(input("Enter Age: "))
#     marks = float(input("Enter Marks: "))

#     student = Student(sid, name, age, marks)
#     students.append(student)
#     print("Student Added Successfully!")

# def display_students():
#     for s in students:
#         s.display()
#         print("----------------")

# def search_student():
#     sid = int(input("Enter Student ID: "))
#     for s in students:
#         if s.sid == sid:
#             s.display()
#             return
#     print("Student Not Found!")

# def highest_marks():
#     if students:
#         s = max(students, key=lambda x: x.marks)
#         print("Highest Marks Student:", s.name, s.marks)
#     else:
#         print("No Students Available")

# def average_marks():
#     if students:
#         avg = sum(s.marks for s in students) / len(students)
#         print("Average Marks:", avg)
#     else:
#         print("No Students Available")

# while True:
#     print("\n1.Add Student")
#     print("2.Display Students")
#     print("3.Search Student")
#     print("4.Highest Marks")
#     print("5.Average Marks")
#     print("6.Exit")

#     ch = int(input("Enter Choice: "))

#     if ch == 1:
#         add_student()
#     elif ch == 2:
#         display_students()
#     elif ch == 3:
#         search_student()
#     elif ch == 4:
#         highest_marks()
#     elif ch == 5:
#         average_marks()
#     elif ch == 6:
#         break
#     else:
#         print("Invalid Choice")






# class Account:
#     def __init__(self, acc_no, name, balance):
#         self.acc_no = acc_no
#         self.name = name
#         self.balance = balance
#         self.history = []

#     def deposit(self, amount):
#         if amount > 0:
#             self.balance += amount
#             self.history.append(("Deposit", amount))
#             print("Amount Deposited Successfully")

#     def withdraw(self, amount):
#         if amount <= 0:
#             print("Enter valid amount")
#         elif amount > self.balance:
#             print("Insufficient Balance")
#         else:
#             self.balance -= amount
#             self.history.append(("Withdraw", amount))
#             print("Withdrawal Successful")

#     def check_balance(self):
#         print("Balance:", self.balance)

#     def transactions(self):
#         for t in self.history:
#             print(t)


# accounts = {}

# def create_account():
#     acc = int(input("Enter Account Number: "))
#     if acc in accounts:
#         print("Account Already Exists")
#         return

#     name = input("Enter Name: ")
#     balance = float(input("Enter Opening Balance: "))
#     accounts[acc] = Account(acc, name, balance)
#     print("Account Created")

# while True:
#     print("\n1.Create Account")
#     print("2.Deposit")
#     print("3.Withdraw")
#     print("4.Check Balance")
#     print("5.Transaction History")
#     print("6.Exit")

#     ch = int(input("Enter Choice: "))

#     if ch == 1:
#         create_account()
#     elif ch in [2, 3, 4, 5]:
#         acc = int(input("Enter Account Number: "))
#         if acc not in accounts:
#             print("Account Not Found")
#             continue

#         a = accounts[acc]

#         if ch == 2:
#             amount = float(input("Enter Amount: "))
#             a.deposit(amount)
#         elif ch == 3:
#             amount = float(input("Enter Amount: "))
#             a.withdraw(amount)
#         elif ch == 4:
#             a.check_balance()
#         elif ch == 5:
#             a.transactions()
#     elif ch == 6:
#         break
#     else:
#         print("Invalid Choice")






# class Book:
#     def __init__(self, bid, title, author):
#         self.bid = bid
#         self.title = title
#         self.author = author
#         self.issued = False


# books = {}
# issued_books = set()

# def add_book():
#     bid = int(input("Enter Book ID: "))
#     if bid in books:
#         print("Book Already Exists")
#         return

#     title = input("Enter Title: ")
#     author = input("Enter Author: ")
#     books[bid] = Book(bid, title, author)
#     print("Book Added")

# def display_books():
#     for b in books.values():
#         status = "Issued" if b.issued else "Available"
#         print(b.bid, b.title, b.author, status)

# def issue_book():
#     bid = int(input("Enter Book ID: "))
#     if bid in books and not books[bid].issued:
#         books[bid].issued = True
#         issued_books.add(bid)
#         print("Book Issued")
#     else:
#         print("Book Not Available")

# def return_book():
#     bid = int(input("Enter Book ID: "))
#     if bid in issued_books:
#         books[bid].issued = False
#         issued_books.remove(bid)
#         print("Book Returned")
#     else:
#         print("Book Was Not Issued")

# def search_book():
#     key = input("Enter Title or Author: ").lower()
#     for b in books.values():
#         if key in b.title.lower() or key in b.author.lower():
#             print(b.bid, b.title, b.author)

# while True:
#     print("\n1.Add Book")
#     print("2.Display Books")
#     print("3.Issue Book")
#     print("4.Return Book")
#     print("5.Search Book")
#     print("6.Count Books")
#     print("7.Exit")

#     ch = int(input("Enter Choice: "))

#     if ch == 1:
#         add_book()
#     elif ch == 2:
#         display_books()
#     elif ch == 3:
#         issue_book()
#     elif ch == 4:
#         return_book()
#     elif ch == 5:
#         search_book()
#     elif ch == 6:
#         print("Available:", len(books) - len(issued_books))
#         print("Issued:", len(issued_books))
#     elif ch == 7:
#         break






# class Employee:
#     def __init__(self, eid, name, department, salary):
#         self.eid = eid
#         self.name = name
#         self.department = department
#         self.salary = salary

#     def display(self):
#         print(self.eid, self.name,
#               self.department, self.salary)


# employees = []

# def add_employee():
#     eid = int(input("Enter Employee ID: "))
#     name = input("Enter Name: ")
#     dept = input("Enter Department: ")
#     salary = float(input("Enter Salary: "))

#     employees.append(Employee(eid, name, dept, salary))
#     print("Employee Added")

# def search_employee():
#     eid = int(input("Enter Employee ID: "))
#     for e in employees:
#         if e.eid == eid:
#             e.display()
#             return
#     print("Employee Not Found")

# def department_wise():
#     dept = input("Enter Department: ").lower()
#     for e in employees:
#         if e.department.lower() == dept:
#             e.display()

# def highest_salary():
#     if employees:
#         e = max(employees, key=lambda x: x.salary)
#         print("Highest Paid:", e.name, e.salary)
#     else:
#         print("No Employees")

# def average_salary():
#     if employees:
#         avg = sum(e.salary for e in employees) / len(employees)
#         print("Average Salary:", avg)
#     else:
#         print("No Employees")

# while True:
#     print("\n1.Add Employee")
#     print("2.Search Employee")
#     print("3.Department Wise")
#     print("4.Highest Salary")
#     print("5.Average Salary")
#     print("6.Display All")
#     print("7.Exit")

#     ch = int(input("Enter Choice: "))

#     if ch == 1:
#         add_employee()
#     elif ch == 2:
#         search_employee()
#     elif ch == 3:
#         department_wise()
#     elif ch == 4:
#         highest_salary()
#     elif ch == 5:
#         average_salary()
#     elif ch == 6:
#         for e in employees:
#             e.display()
#     elif ch == 7:
#         break






# class Product:
#     def __init__(self, pid, name, price):
#         self.pid = pid
#         self.name = name
#         self.price = price


# class ShoppingCart:
#     def __init__(self):
#         self.cart = {}

#     def add_product(self, product, qty):
#         if qty <= 0:
#             print("Invalid Quantity")
#             return
#         if product.pid in self.cart:
#             self.cart[product.pid][1] += qty
#         else:
#             self.cart[product.pid] = [product, qty]
#         print("Product Added")

#     def remove_product(self, pid):
#         if pid in self.cart:
#             del self.cart[pid]
#             print("Product Removed")
#         else:
#             print("Product Not Found")

#     def update_quantity(self, pid, qty):
#         if pid in self.cart and qty > 0:
#             self.cart[pid][1] = qty
#             print("Quantity Updated")
#         else:
#             print("Invalid Product or Quantity")

#     def total_bill(self):
#         total = sum(p.price * qty
#                     for p, qty in self.cart.values())
#         discount = 0

#         if total > 5000:
#             discount = total * 0.10

#         final = total - discount

#         print("Total:", total)
#         print("Discount:", discount)
#         print("Final Bill:", final)

#     def invoice(self):
#         print("\n----- INVOICE -----")
#         for p, qty in self.cart.values():
#             print(p.name, qty, p.price * qty)
#         self.total_bill()


# products = {
#     1: Product(1, "Laptop", 40000),
#     2: Product(2, "Mouse", 500),
#     3: Product(3, "Keyboard", 1000)
# }

# cart = ShoppingCart()

# while True:
#     print("\n1.Show Products")
#     print("2.Add Product")
#     print("3.Remove Product")
#     print("4.Update Quantity")
#     print("5.Generate Invoice")
#     print("6.Exit")

#     ch = int(input("Enter Choice: "))

#     if ch == 1:
#         for p in products.values():
#             print(p.pid, p.name, p.price)

#     elif ch == 2:
#         pid = int(input("Enter Product ID: "))
#         qty = int(input("Enter Quantity: "))
#         if pid in products:
#             cart.add_product(products[pid], qty)
#         else:
#             print("Product Not Found")

#     elif ch == 3:
#         pid = int(input("Enter Product ID: "))
#         cart.remove_product(pid)

#     elif ch == 4:
#         pid = int(input("Enter Product ID: "))
#         qty = int(input("Enter New Quantity: "))
#         cart.update_quantity(pid, qty)

#     elif ch == 5:
#         cart.invoice()

#     elif ch == 6:
#         break






# class Patient:
#     def __init__(self, pid, name, age, disease):
#         self.pid = pid
#         self.name = name
#         self.age = age
#         self.disease = disease
#         self.doctor = None


# class Doctor:
#     def __init__(self, did, name, specialization):
#         self.did = did
#         self.name = name
#         self.specialization = specialization


# patients = {}
# doctors = {}
# diseases = set()

# def register_patient():
#     pid = int(input("Enter Patient ID: "))
#     if pid in patients:
#         print("Patient Already Registered")
#         return

#     name = input("Enter Name: ")
#     age = int(input("Enter Age: "))
#     disease = input("Enter Disease: ")

#     patients[pid] = Patient(pid, name, age, disease)
#     diseases.add(disease.lower())
#     print("Patient Registered")

# def add_doctor():
#     did = int(input("Enter Doctor ID: "))
#     if did in doctors:
#         print("Doctor Already Exists")
#         return

#     name = input("Enter Doctor Name: ")
#     spec = input("Enter Specialization: ")
#     doctors[did] = Doctor(did, name, spec)
#     print("Doctor Added")

# def search_patient():
#     pid = int(input("Enter Patient ID: "))
#     if pid in patients:
#         p = patients[pid]
#         print(p.pid, p.name, p.age, p.disease)
#     else:
#         print("Patient Not Found")

# def disease_wise():
#     disease = input("Enter Disease: ").lower()
#     for p in patients.values():
#         if p.disease.lower() == disease:
#             print(p.pid, p.name, p.disease)

# def assign_doctor():
#     pid = int(input("Enter Patient ID: "))
#     did = int(input("Enter Doctor ID: "))

#     if pid in patients and did in doctors:
#         patients[pid].doctor = doctors[did].name
#         print("Doctor Assigned")
#     else:
#         print("Invalid Patient or Doctor ID")

# while True:
#     print("\n1.Register Patient")
#     print("2.Add Doctor")
#     print("3.Search Patient")
#     print("4.Disease Wise Patients")
#     print("5.Assign Doctor")
#     print("6.Display Patients")
#     print("7.Exit")

#     ch = int(input("Enter Choice: "))

#     if ch == 1:
#         register_patient()
#     elif ch == 2:
#         add_doctor()
#     elif ch == 3:
#         search_patient()
#     elif ch == 4:
#         disease_wise()
#     elif ch == 5:
#         assign_doctor()
#     elif ch == 6:
#         for p in patients.values():
#             print(p.pid, p.name, p.age,
#                   p.disease, p.doctor)
#     elif ch == 7:
#         break






# class Movie:
#     def __init__(self, name, seats, price):
#         self.name = name
#         self.seats = seats
#         self.price = price
#         self.bookings = {}


# movies = {
#     1: Movie("Avatar", 50, 200),
#     2: Movie("Pushpa", 40, 150),
#     3: Movie("Animal", 30, 180)
# }

# booked_ids = set()

# def display_movies():
#     for mid, m in movies.items():
#         print(mid, m.name, "Seats:", m.seats,
#               "Price:", m.price)

# def book_ticket():
#     mid = int(input("Enter Movie ID: "))
#     if mid not in movies:
#         print("Movie Not Found")
#         return

#     qty = int(input("Enter Number of Tickets: "))
#     m = movies[mid]

#     if qty <= 0:
#         print("Invalid Quantity")
#     elif qty <= m.seats:
#         bid = int(input("Enter Booking ID: "))
#         if bid in booked_ids:
#             print("Booking ID Already Exists")
#             return

#         m.seats -= qty
#         m.bookings[bid] = qty
#         booked_ids.add(bid)

#         print("Booking Successful")
#         print("Total Price:", qty * m.price)
#     else:
#         print("Seats Not Available")

# def cancel_ticket():
#     mid = int(input("Enter Movie ID: "))
#     bid = int(input("Enter Booking ID: "))

#     if mid in movies and bid in movies[mid].bookings:
#         qty = movies[mid].bookings.pop(bid)
#         movies[mid].seats += qty
#         booked_ids.remove(bid)
#         print("Booking Cancelled")
#     else:
#         print("Booking Not Found")

# while True:
#     print("\n1.Display Movies")
#     print("2.Book Tickets")
#     print("3.Cancel Tickets")
#     print("4.Exit")

#     ch = int(input("Enter Choice: "))

#     if ch == 1:
#         display_movies()
#     elif ch == 2:
#         book_ticket()
#     elif ch == 3:
#         cancel_ticket()
#     elif ch == 4:
#         break





# class Question:
#     def __init__(self, question, options, answer):
#         self.question = question
#         self.options = options
#         self.answer = answer


# class Student:
#     def __init__(self, name):
#         self.name = name
#         self.answers = {}

#     def exam(self, questions):
#         score = 0

#         for i, q in enumerate(questions):
#             print("\n", i + 1, q.question)

#             for option in q.options:
#                 print(option)

#             ans = input("Enter Answer (A/B/C/D): ").upper()
#             self.answers[i] = ans

#             if ans == q.answer:
#                 score += 1

#         print("\n----- RESULT -----")
#         print("Student:", self.name)
#         print("Score:", score, "/", len(questions))

#         for i, q in enumerate(questions):
#             print("\nQuestion:", q.question)
#             print("Your Answer:", self.answers[i])
#             print("Correct Answer:", q.answer)

#             if self.answers[i] == q.answer:
#                 print("Correct")
#             else:
#                 print("Incorrect")


# questions = [
#     Question("Python is a?", 
#              ("A. Language", "B. Car",
#               "C. Game", "D. Food"), "A"),

#     Question("Which is a list?",
#              ("A. {}", "B. []",
#               "C. ()", "D. <>"), "B"),

#     Question("Which keyword creates a class?",
#              ("A. def", "B. if",
#               "C. class", "D. for"), "C"),

#     Question("Which data type is immutable?",
#              ("A. List", "B. Dictionary",
#               "C. Set", "D. Tuple"), "D")
# ]

# name = input("Enter Student Name: ")
# student = Student(name)

# print("\nWelcome to Online Examination")
# student.exam(questions)





# class Contact:
#     def __init__(self, name, mobile, email):
#         self.name = name
#         self.mobile = mobile
#         self.email = email

#     def display(self):
#         print("Name:", self.name)
#         print("Mobile:", self.mobile)
#         print("Email:", self.email)


# contacts = {}
# mobile_numbers = set()

# def add_contact():
#     name = input("Enter Name: ")
#     mobile = input("Enter Mobile: ")

#     if mobile in mobile_numbers:
#         print("Mobile Number Already Exists")
#         return

#     email = input("Enter Email: ")

#     contacts[mobile] = Contact(name, mobile, email)
#     mobile_numbers.add(mobile)

#     print("Contact Added")

# def display_contacts():
#     if not contacts:
#         print("No Contacts Available")

#     for c in contacts.values():
#         c.display()
#         print("---------------")

# def search_contact():
#     name = input("Enter Name: ").lower()
#     found = False

#     for c in contacts.values():
#         if name in c.name.lower():
#             c.display()
#             found = True

#     if not found:
#         print("Contact Not Found")

# def update_contact():
#     mobile = input("Enter Mobile Number: ")

#     if mobile in contacts:
#         name = input("Enter New Name: ")
#         email = input("Enter New Email: ")

#         contacts[mobile].name = name
#         contacts[mobile].email = email

#         print("Contact Updated")
#     else:
#         print("Contact Not Found")

# def delete_contact():
#     mobile = input("Enter Mobile Number: ")

#     if mobile in contacts:
#         del contacts[mobile]
#         mobile_numbers.remove(mobile)
#         print("Contact Deleted")
#     else:
#         print("Contact Not Found")


# while True:
#     print("\n1.Add Contact")
#     print("2.Display Contacts")
#     print("3.Search Contact")
#     print("4.Update Contact")
#     print("5.Delete Contact")
#     print("6.Exit")

#     ch = int(input("Enter Choice: "))

#     if ch == 1:
#         add_contact()
#     elif ch == 2:
#         display_contacts()
#     elif ch == 3:
#         search_contact()
#     elif ch == 4:
#         update_contact()
#     elif ch == 5:
#         delete_contact()
#     elif ch == 6:
#         break
#     else:
#         print("Invalid Choice")





# class Menu:
#     def __init__(self):
#         self.items = {
#             "Pizza": 250,
#             "Burger": 100,
#             "Sandwich": 80,
#             "Momos": 120,
#             "Pasta": 180
#         }

#     def display_menu(self):
#         print("\n----- MENU -----")
#         for item, price in self.items.items():
#             print(item, ":", price)


# class Restaurant:
#     def __init__(self):
#         self.order = []

#     def take_order(self, menu):
#         item = input("Enter Food Item: ").title()

#         if item in menu.items:
#             qty = int(input("Enter Quantity: "))

#             if qty > 0:
#                 self.order.append((item, qty))
#                 print("Order Added")
#             else:
#                 print("Invalid Quantity")
#         else:
#             print("Item Not Available")

#     def generate_bill(self, menu):
#         if not self.order:
#             print("No Items Ordered")
#             return

#         total = 0

#         print("\n----- FINAL BILL -----")

#         for item, qty in self.order:
#             price = menu.items[item] * qty
#             total += price
#             print(item, "x", qty, "=", price)

#         gst = total * 0.05
#         final_bill = total + gst

#         print("----------------------")
#         print("Total Amount:", total)
#         print("GST (5%):", gst)
#         print("Final Bill:", final_bill)


# menu = Menu()
# restaurant = Restaurant()

# while True:
#     print("\n1.Display Menu")
#     print("2.Place Order")
#     print("3.Generate Bill")
#     print("4.Exit")

#     ch = int(input("Enter Choice: "))

#     if ch == 1:
#         menu.display_menu()
#     elif ch == 2:
#         restaurant.take_order(menu)
#     elif ch == 3:
#         restaurant.generate_bill(menu)
#     elif ch == 4:
#         break
#     else:
#         print("Invalid Choice")
