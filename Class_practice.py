# class Computer:
#     def config(self):
#         print("i5, 9th gen")
#     def model(self):
#         print("Gaming")
#
# c1 = Computer()
#
# ###This is one way to calling a function in a class
# #As we already defined/assigned computer to c1
# c1.config()
# c1.model()
#
# ###The second way to calling a function is
# #to call a function in a class, we need to call class first as the function belongs to that class.
# #then we should pass the the object as the argument/parameter in the function as self.
# Computer.config(c1)
# Computer.model(c1)



# class Computer:
#     def __init__(self):
#         print("im in init function")
#     def new_func(self):
#         print("Im in the new function")
#
# O1 = Computer()
# O1.new_func()


# class Computer:
#     def __init__(self, ram, processor):
#         self.ram = ram
#         self.processor = processor
#
#     def config(self):
#         print(f"The ram of the cpu is {self.ram} and the processor is {self.processor}")
#
# ###Creating object
# com1 = Computer(16,"i5 9th gen")
# com2 = Computer(8,"i3 12th gen")
#
# ##first method
# Computer.config(com1)
# Computer.config(com2)
# ##second method
# com1.config()
# com2.config()


###Inheritance
class A:
    def feature1(self):
        print("printing feature 1")
###Inherited the methods of class A in class B
class B(A):
    def feature2(self):
        print("printing feature 2")
###Inherited the methods of Class A and Class B in Class C
class C(A,B):
    def feature3(self):
        print("printing feature 3")

###Created object for class A and can have only one method
a1 = A()
a1.feature1()
# ###Created object for class B and can have 2 methods accessible, one from class A and one from Class B
b1 = B()
b1.feature1()
b1.feature2()
###Like above the below object has 3 methods accessible, as it inherits class a and class b methods
c1 = C()
c1.feature1()
c1.feature2()
c1.feature3()




















