class Rectangle:
    def __init__(self, length=12, breadth=8):
        self.__length = length
        self.__breadth = breadth
        print("Length:", self.__length)
        print("Breadth:", self.__breadth)
        print("Area:", self.__length * self.__breadth)


rect = Rectangle()
