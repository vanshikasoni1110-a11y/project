# expence track tool 

expenses = []
print("Welcome to Expense Tracker:")

while True:
    print("======Menu======")
    print("1.Add Expense")
    print("2.view expense")
    print("3.total spending")
    print("4.Exit")
    
    choice = int(input("Enter your choice :"))
    if (choice == 1):
       date = input("which date you will spend:")
       category = input("which type you will spend on it like (food,dress,makeup,etc):")
       description = input("detailed about the expense you will spend there:")
       amount = float( input("Enter  the amount:"))

       expense = {
           "date":date,
           "category":category,
           "description":description,
           "amount":amount,
       }

       expenses.append(expense)
       print("\nexpenses added success fully")

    #  view the expenses
    elif(choice == 2):
            if(len(expenses) == 0):
               print("firstly spend thee money ")
            else:
               print(" this is your all expenses that would you expenses")
               count = 1
               for eachspend in expenses:
                   print(f"total spends{count} ->{eachspend['date']},{eachspend['category']},{eachspend['description']},{eachspend['amount']}")
                   count = count + 1
    
    # 3. View total spending 
    elif(choice==3):
        total = 0
        for eachspend in expenses:
            total = total + eachspend["amount"]
        print("\n total spend = ",total)
    

    # 4. exit
    elif(choice == 4):
        print("thankyou for using this system")
        break


    else:
        print("you are nig nog already you have four choices so why you choosen another one")


                   
    
