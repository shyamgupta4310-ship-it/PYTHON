# both =[]
# even =[]
# odd = []
# for i in range(1,21):
#     if i%2==0 and i%3 != 0:
#         even.append(i)
#     elif i%2==0 and i%3==0:
#         both.append(i)
#     else: 
#         i%3==0
#         odd.append(i)


# print(f"even: {even}. Both: {both}, Odd: {odd}")



# both =[]
# even =[]
# odd = []
# for i in range(1,21):
#     if i%2==0 and i%3 != 0:
#         print("even",i)
#     elif i%2==0 and i%3==0:
#         print("both",i)
#     else: 
#         i%3==0
#         print("Odd",i)

# num = int(input("Enter a number: "))
# isprime = True

# if num<=0:
#     print("Enter a positive number")
#     isprime =False

# if num==1:
#     print("not a prime number")
#     isprime=False

# for i in range(2,num):
#     if num % i== 0:
#         print("not a prime number")
#         isprime ==False
#         break
 
#     else:
#         pass
#     if isprime==True:
#         print("prime number")



# num=int(input("Enter number: ")) 
# isprime=True
# if num<=0:  #1
#     print("Enter a positive number")
#     isprime=False

# if num==1: #2
#     print("Not a prime number")
#     isprime=False
# for i in range(2,num):
#     #ITERATIVE CONDITIONS #3
#     if num % i==0:  
#         print("Not a prime number")
#         isprime=False
#         break
#     else:
#         pass
# if isprime==True:
#     print("Prime number")



num=int(input("Enter a number: "))
isprime=True
if num<=0:
    print("Enter a positive number")
    isprime =False
if num==1:
    print("Not a prime number")
    isprime =False
for i in range(2,num):
    if num%i ==0:
        print("Not a prime number")
        isprime= False
        break
    else:
        pass
if isprime==True:
    print("prime number") 


# even =[]
# odd = []
# primenumber=[]
# isprime=True
# L=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
# for i in L:
#     if i%2==0:
#         even.append(i) 
#     elif i%3:
#         odd.append(i)

# for i in L:
#     if i%L==0:
#             isprime=False


#     else:
#         print("prime number")
#         primenumber.append(i)
#         isprime==True


# print(f"Even: {even}, Odd: {odd})")

