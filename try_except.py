class YoureNotAble(BaseException):
    def __init__(self,mag):
        super().__init__(mag)
a  = int (input("Enter A Number : "))
if a>=25:
    print("Youre Aligible .......")
else:
      raise YoureNotAble(f"Hello Bro Youre  {a} but we need above or eqal 25 " )
        
