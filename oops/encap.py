class Account:
    def __init__(self , balence ):
        self.balence = balence

    def deposite(self , amount):
        pin = "1234"
        f = input("Enter your pin : " )
        if pin==f :
            self.balence+=amount
        else:
            print("Please Enter youre Valid pin ")
    def withdraw(self , amount):
        if(amount>self.balence):
            print("Don't have efficient balence ")
        pin = "1234"
        f = input("Enter your pin : " )
        if pin==f :
            self.balence-=amount
        else:
            print("Please Enter youre Valid pin ")
        

    def get_bal(self):
        print("The remaining balence" , self.balence)
        

acc = Account(100)
acc.deposite(1000)
acc.withdraw(100000)
acc.get_bal()

