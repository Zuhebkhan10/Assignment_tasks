import random

# Generate random registration numbers for students
registrations=[random.randint(100,120)
              for i in range(5)]

# Available subjects
subjects=['python','sql','powerBI','excel','AI','Ml']

print("valid registration numbers",registrations)
reg=int(input("Enter your registration number "))

# check the registration
if reg in registrations:
    subject=input("Enter your exam subject ").lower()

# check the subject availability
    if subject in subjects:
        password=input("Enter your exam password ")

        # exam_password
        exam_pass="1234"
        if password==exam_pass:
            print("Login Successful Start Your Exam ")
        else:
            print("Wrong password ")
    else:
        print("Subject not available")
else:
    print("Registration Failed")
