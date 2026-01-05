staff_identification = input("Are you a staff member? (y/n):")
if staff_identification.lower() == 'y':
    access_level = int(input("What is access level?:"))
    if access_level >= 5:
        print("Access granted.")
    else:
        print("Access denied: insufficient access level.")
else:
    print("Access denied: staff only.")