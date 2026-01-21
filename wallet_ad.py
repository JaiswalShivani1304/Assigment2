class Wallet:

  wallet_count =0
  wallet={}
  
  def __init__(self,owner_name:str,balance:int):
    Wallet.wallet_count+=1
    self.id= Wallet.wallet_count

    self.owner_name = owner_name
    self.balance = balance
    if balance<0:
      self.balance=0
    else:
      self.balance=balance 

    Wallet.wallet[self.id]=self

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
  
  def check_balance(self):
    print(f"{self.owner_name} current balance in your wallet is {self.balance}")
  
  # optional

  def weekly_allowance(self,amount):
    self.balance=self.balance+amount
    return self.balance
  
  def saving_goal(self,savingAmount):
    return self.balance >= savingAmount

  def coupon(self,amount, discount):
    if(discount == 20):
      discount= amount* 0.2
      if(discount>1000):
        discount=1000
    else:    
      discount = amount * (discount/100)
      
    finalAmount = amount - discount

    if(finalAmount<= self.balance):
      self.balance -= finalAmount
      print(f"After applying discount, decreased {finalAmount} from your wallet. Now your current balance is {self.balance}")
    else:
      print("Insufficient balance")


w1=Wallet("Shivani",5000)
w2=Wallet("Amit",2000)
# print(w1.owner_name,w1.balance)

while True:
  print("Wallets are: ")
  print("0. Exit")
  for id, obj in Wallet.wallet.items():
    print(f"{id}. {obj.owner_name}")

  choose= int(input("Select the wallet: "))
  if choose==0:
    break

  wallet =Wallet.wallet[choose]


  while True:
    print("Choose the number which you want: \n 1.Add money\n 2.Spend money\n 3.Add weekly allowance\n 4.Check saving goal\n 5.Apply Coupan\n 6.Check Balance\n 7.Exit")

    n= int(input("Enter the number: "))

    if n==1:
      amount= int (input("Enter the amount which you want to add in your balance: "))
      wallet.add_money(amount)

    elif n==2:
      amount= int(input("Enter the amount which you want to spend: "))
      wallet.spend_money(amount)

    elif n==3:
      amount= int(input("Enter your weekly allowance which you want to add in the balance: "))
      print("Balnce in your account is ",wallet.weekly_allowance(amount))

    elif n==4:
      savingAmount=int(input("Enter the saving goal amount to check whether it is reached or not: "))
      print(wallet.saving_goal(savingAmount))

    elif n==5:
      amount=int(input("Enter the amount on which you want to apply discount: "))
      discount= int(input("Enter the discont which you want to apply on the above given amount: "))
      wallet.coupan(amount, discount)

    elif n==6:
      wallet.check_balance()

    elif n==7:
      break

    else:
      print("Invalid choice")      

