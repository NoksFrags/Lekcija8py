class Myclass:
    def __init__(self):
        self.__private_variable = "This is a private variable"

    def __private_method(self):
        return self.__private_variable

my_class = Myclass()

print(my_class.__private_variable)  # This will raise an AttributeError
my_class.__private_method()  # This will also raise an AttributeError