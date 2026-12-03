#initialize an empty list to store expense records
expensesList = []
isRunning = True

# add new expense
def addExpenses():
    description = input(f"Enter your description: ")
    category = input(f"Category (Food, Transport, Bills): ")
    amount = int(input("Enter amount: "))

    if amount <= 0: 
        print(f"Error! Amount must be greater than zero.")
        return

    addRecord = {"description": description,
                "category": category,
                "amount": amount}
    
    expensesList.append(addRecord)
    print("Expense added successfully.")

# view All recorded expenses    
def viewExpenses():
    if expensesList == []:
        print(f"No expenses recorded yet.")
        return

    print("--- Expense List ---")
    for index in range(len(expensesList)):
        item = expensesList[index]
        print(f"{index + 1}. {item['description']} [{item['category']}] - {item['amount']:.2f}")


# calculate total spending
def calculatetotal():
    totalAmount = 0
    for item in expensesList:
        totalAmount += item["amount"]
    print(f"total Expenses: {totalAmount:.2f}")

# Delete expenses bu number
def deleteExpenses():
    viewExpenses()
    if expensesList == []:
        return

    try:
        itemNumber = int(input("Enter number to delete: "))
    except:
        print("Invalid item number.")
        return

    targetIndex = itemNumber -1

    if 0 <= targetIndex < len(expensesList):
        expensesList.pop(targetIndex)
        print("Expense removed")
    else:
        print("Invalid item number.")


#Main program loop
while isRunning == True:
    print("1. Add expense")
    print("2. View expense")
    print("3. View total")
    print("4. Delete expense")
    print("5. Exit")
    choice = int(input("Enter an option (1-5): "))

    match choice:
        case 1:
            addExpenses()
        case 2:
            viewExpenses()
        case 3:
            calculatetotal()
        case 4:
            deleteExpenses()
        case 5:
            isRunning == False
            print("Exiting Expense Tracker.")
        case _:
            print("Invalid option. Please Enter the right option")
    

#the issue is the identation for line 31 cannot access the local variable - check identation
#second is I cannot delete the expense - solution adjust indent 'return' 
#LIST, FUNCTION, CONDITIONAL, FOR&WHILE LOOP, MATCH/SWITCH