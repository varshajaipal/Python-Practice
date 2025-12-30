# for i in "apple":
#   print(i)

# for i in range(5):
#     print(i)  

# for i in range(1,11):
#   print(i,"x2=",i*2)

# a=int(input("Enter a : "))
# b=int(input("Enter b : "))
# for i in range(a+1,b):
#     print(i)

# for i in range(2,11,2):
#     print(i)


# count=0
# for i in range(1,11):
#   if(i%2==0):
#     count+=1
#     print(i,"count=",count)
#   else:
#     print("")


# sum=0
# n=int(input("Enter n : "))
# for i in range(1,n+1):
#     sum=sum+i
# print("Sum =",sum)

list=[]
for i in range(3):
    n=int(input("Enter number"+str(i)))
    list.append(n)
print(list)


sum=0
avg=0
for i in list:
    sum=sum+i
    avg=sum/len(list)
print("Sum =",sum)
print("Avg =",avg)