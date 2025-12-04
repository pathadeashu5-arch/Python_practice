# import sys
#
# a = int(sys.argv[0])
# print(a)

# i = 1
# j = 1
# while i <= 5:
#     print("hey")
#     while j<=4:
#         print("hi")
#         j+=1
#         break
#     i+=1

###using for loop
# x = int(input("Please enter how many candy you want: "))
# for i in range(x):
#     print("candy")
#
# ###Using While loop
# y = int(input("Please enter the amount of candy you want: "))
# i = 1
# while i<=y:
#     print("candy",end=" ")
#     i+=1

###need to print no form 1-100 but the no should not be divisible by 3 and 9
# i = 1
# for i in range(1,101):
#     if i % 3 == 0 or i%9 == 0:
#         continue
#     else:
#         print(i, end=" ")

# i = 1
# while i <= 4:
#     print("#"*4)
#     i+=1

###using for loop
# for i in range(9):
#     for j in range(i):
#         print("#", end="")
#     print()

###Printing a cristmas tree

# n = 20
# for i in range(1,int((n/2)+1)):
#     print(" "*int(n/2 - i)+ "*"*i+"*"*(i-1))
# for i in range(3):
#     print(" "*int(n/2-2)+"*"*3)


###checking whether the list is sorted
# lis = [2,1]
# a=0
# for i in range(1,len(lis)):
#     if lis[i]<lis[i-1]:
#         a=1
#         print("Not sorted")
#         break
# if a==0:
#     print("sorted")

###prime number
# num = 10
# for i in range(2,num):
#     if num % i == 0:
#         print("not prime no")
#         break
#     else:
#         print("prime no")
#         break


# n = 9
# for i in range(1,n+1):
#     if i == 1 or i ==n:
#         print("#"*n)
#     else:
#         print("#"*1 +(" "*(int(n-2))+"#"*1))

# n = int(input("please enter the size of cristmas tree: "))
# for i in range(1,int(n/2+1)):
#     print(" "*int(n/2-i)+"*"*i+"*"*(i-1))


###positonal argument and keyword argument
# def new(a,*b):
#     print(a)
#     for i in b:
#         print(i)
#
# new(5, "ashutosh","narsimha","anil","arpan","suri")

def new1(c, **d):
    print(c)
    print(d)



new1("dict_values_are_given_below",name="ashutosh", age="27")








