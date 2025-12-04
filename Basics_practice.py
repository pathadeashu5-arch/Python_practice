sentence = "hello world"
# new = ""
# for i in sentence:
#     new = i+new
# print(new)

# new = sentence.split(" ")
# new1 = ""
# for i in new:
#     new1 = i+" "+new1
# print(len(new1[:-1]))


### second largest no in list
# lis = [2,3,5,2,5,7,25,7,3,1,4,78,3,24]
# first_lar= -float("infinity")
# for i in lis:
#     if i >first_lar:
#         first_lar = i
# second_lar = -float("infinity")
# for i in lis:
#     if i>second_lar and i<first_lar:
#         second_lar = i
#
# print(second_lar)


###second smallest no
lis = [3,5,5,7,25,7,3,1,4,78,3,24]
first_largest = float("infinity")
for i in lis:
    if i <first_largest:
        first_largest = i
second_largest = float("infinity")
for i in lis:
    if i<second_largest and i>first_largest:
        second_largest = i
print(f"second smallest no is: {second_largest}")



