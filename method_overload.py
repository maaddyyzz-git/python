class Calculator:
    @staticmethod
    def addition(*args):
        if len(args) == 3 :
            return args[0] + args[1] + args[2]
        elif len(args) == 2 :
            return  args[0] + args[1]
        else:
            raise TypeError ("addition() takes 2 or 3 positional arguments")



C = Calculator()
print(C.addition(10, 5))

print(C.addition(10, 5, 8))

print(C.addition(10.15, 5.56))
