class BooK:
    def __init__(self,title,author = None,price = None):
        self.__title = title
        self.__author = author
        self.__price = price
    def display(self):
        print("Title : \t",self.__title)
        if self.__author:
            print("Author : \t",self.__author)
        if self.__price :
            print("Price : \t",self.__price,"Rs")

b = BooK("Fifty Shades")
b.display()

b2 = BooK("A Song of Ice and Fire","George R.R Martin")
b2.display()

b3 = BooK("Fire and Blood", "George R.R Martin",4500)
b3.display()