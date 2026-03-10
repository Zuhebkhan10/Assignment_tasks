security_code=int(input("Enter the security code "))

if security_code==5506:
    department=input("Enter your department ")

    if department.lower()=="finance":
        access_level=int(input("Enter your access level "))

        if access_level>=5:
            print("Access granted welcome to the meeting room ")
        else:
            print("Access denied department not allowed")
else:
    print("Invalid security code")