balance = 1000.0
while True:
  print("\n===== SIMPLE BANKING SYSTEM =====")
  print("1. Check Balance")
  print("2. Deposit Money")
print("3. Withdraw Money")
print("Exit")
choice = input("Enter your choice: ")
if choice == "1":
  print("Your balance is: Rs.",balance)
elif choice == "2":
  amount = float(input("Enter deposit amount: "))
  if amount > 0:
    balance += amount
    print("Deposit successful!")
    print("Updated balance: Rs.", balance)
  else:
    print("Enter a valid amount.")
  elif choice == "3":
    amount = float(input("Enter withdrawl amount: "))
    if amount <= 0:
      print("Enter a valid amount.")
    elif amount <= balance:
      balance -= amount
      print("Withdrawal successful!")
      print("Remaining balance: Rs.", balance)
    else:
      print("Insufficient balance!")
    elif choice == "4":
      print("Thank you for using our banking system!")
      break
else:
print("Invalid choice. Please try again.")
