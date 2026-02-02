age_input = input("Enter your age: ")
if age_input.isdigit():
    age = int(age_input)
    
    if 0 <= age <= 90:
        print("Age is valid.")
        
        if age % 2 == 0:
            print("Your age is even.")
        else:
            print("Your age is odd.")
    else:
        print("Error: BRO Are you dead.")
else:
    print("Error: BRO are you a fetus")
