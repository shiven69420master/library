class Book:
    def __init__ (self, title, year_made, author):
        self.title = title
        self.author= author
        self.year_made= year_made
        self.__is_borrowed= False
    def borrow(self):
        if self.__is_borrowed==False:
            return "Returned like a good boy"
        elif self.__is_borrowed==True:
            return "Borrowed !"
        else:
            pass

obj=Book("How to Cook", "1754", "Henry Imeson-Fowler")
print(obj.borrow())

       