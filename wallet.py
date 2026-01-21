class Wallet:
  def __init__(self,owner_name:str,balance:int):
    self.owner_name = owner_name
    self.balance = balance
    if balance<0:
      self.balance=0
    else:
      self.balance=balance  

  def add_money(self,amount):
    self.balance= self.balance+amount
    print(f"{self.owner_name} your total balance is now {self.balance}")

  def spend_money(self,amount):
    if(self.balance>=amount):
      self.balance=self.balance - amount
      print(f"{self.owner_name} total balance in your wallet is {self.balance}")
    else:
      print(f"Not enough money!, total balance in your wallet is {self.balance}") 

  def __add__(self,other):
    combinedWallet=Wallet("Combined Wallet",self.balance+other.balance)
    return (combinedWallet.owner_name,combinedWallet.balance)
  
  def __gt__(self,other):
    return self.balance > other.balance
  
  def __lt__(self,other):
    return self.balance < other.balance
  
  def __eq__(self,other):
    return self.balance == other.balance
  
  # optional

  def weekly_allowance(self,amount):
    self.balance=self.balance+amount
    return self.balance
  
  def saving_goal(self,savingAmount):
    return self.balance >= savingAmount

  def coupon(self,amount, discount,discount_limit):
    # if(discount):
    discount= amount* (discount/100)
    if(discount>discount_limit):
      discount=discount_limit
    # else:    
    #   discount = amount * (discount/100)
      
    finalAmount = amount - discount

    if(finalAmount<= self.balance):
      self.balance -= finalAmount
      print(f"After applying discount, decreased {finalAmount} from your wallet. Now your current balance is {self.balance}")
    else:
      print("Insufficient balance")


w1=Wallet("Shivani",5000)
print(w1.owner_name,w1.balance)
# w1.add_money(6000)
# w1.spend_money(2000)
# w1.add_money(2000)
# print(w1.saving_goal(2000))
# print(w1.coupan(100,10))

# w2= Wallet("Amit",100)
# print(w2.owner_name,w2.balance)
# w2.add_money(500)
# w2.spend_money(300)
# w2.add_money(100)

# w3= w1+w2
# print(w3)

# print(w1>w2)
# print(w1<w2)
# print(w1==w2)

while True:
  print("Choose the number which you want: \n 1.Add money\n 2.Spend money\n 3.Add weekly allowance\n 4.Check saving goal\n 5.Apply Coupan\n 6.Exit")

  n= int(input("Enter the number: "))

  if n==1:
    amount= int (input("Enter the amount which you want to add in your balance: "))
    w1.add_money(amount)

  elif n==2:
    amount= int(input("Enter the amount which you want to spend: "))
    w1.spend_money(amount)

  elif n==3:
    amount= int(input("Enter your weekly allowance which you want to add in the balance: "))
    print("Balnce in your account is ",w1.weekly_allowance(amount))

  elif n==4:
    savingAmount=int(input("Enter the saving goal amount to check whether it is reached or not: "))
    print(w1.saving_goal(savingAmount))

  elif n==5:
    amount=int(input("Enter the amount on which you want to apply discount: "))
    discount= int(input("Enter the discont which you want to apply on the above given amount: "))
    discount_limit= int(input("Enter the discount limit: "))
    w1.coupan(amount, discount,discount_limit)

  elif n==6:
    break

  else:
    print("Invalid choice")      

