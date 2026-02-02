expenses =[] #all expense list in dictionary format
print("Welcome to the expense Tracker.Here we track,Show and calculate your expenses")

while True:
    print("====Menu===")
    print("1.Add Expense")
    print("2.View All Expense")
    print("3.Total Expense Amount")
    print("4.Exit")
    choice =int(input("Please enter your choice: "))
    #add expenses
    if(choice ==1):
        date=input("Plese enter the date: ")
        categary=input("Enter Catagary:(Food/Shopping?Etc...):")
        description=input("Enter your expense detail: ")
        amount=float(input("Enter the amount: "))

        expense={
            "date":date,
            "categary":categary,
            "description":description,
            "amount":amount
        }
        expenses.append(expense)
        print("\n ===Expenses added successfully==")
    #View all expenses
    elif(choice ==2):
        if(len(expenses)==0):
            print("No Expenses Added")
        else:
            print("\n ==Here is your expense List==")
            count=1
            for eachValue in expenses:
                print(f"Expense number {count} --> {eachValue["date"]},{eachValue["categary"]},{eachValue["description"]},{eachValue["amount"]}")
                count=count+1
    #View All expense in amount
    elif(choice == 3):
        total=0
        for eachValue in expenses:
            total= total + eachValue["amount"]
        print("\n Total amount you have used in that day: ",total)
    #Exit from the system
    elif(choice == 4):
        print("Thank you for using our system")
        break
    else:
        print("Invalid keyword,Please try again ")