class book:
    def __int__(self,book_id: int, title: str, author:str,quantity: int = 1):
          self.book_id = book_id
          self.title = title
          self.authour = author
          self.quantity = quantity

    
    def __str__(self):
           return f"[{self.book_id}]{self.title} by{self.authour}(Avilable:{self.quantity})"

    def is_avilable(self):
           return self.quantity > 0
    def borrow_one(self):
        if self.is_Avilable():
           self.quantity -= 1
           return True
    
    def return_one(self):
         self.quantity += 1
