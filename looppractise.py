# count=int(input("enter your count : "))
# frist=0
# next=1
# print(f"{frist} {next}",end=" ")

# fibo=frist+next
# for n in range(0,count-2):
#     print(fibo ,end=" ")                 ####program of fibo_way
#     frist=next
#     next=fibo
#     fibo=frist+next



# count=int(input("enter count :"))
# for n in range(2,count+1):
#     is_primary=True
#     for div in range(2,(n//2)+1):        ###program of primary_numbers
#         if n%div==0:
#             is_primary=False
#             break
#     if is_primary==True:
#         print(n)    

# mystring=input("enter your string : ")
# space=0
# chars=0
# nums=0
# others=0
# for c in mystring:
#     if c.isspace():
#         space+=1
#     elif c.isdigit():
#         nums+=1                                                  ### program of count of characters and numbers and spaces.
#     elif c.isalpha():
#         chars+=1    
#     else:
#         others+=1
# print(f"the counts of numbers is{nums} and characters is {chars} and spaces is {space} and others {others}") 



# correct_pass="fatma_monsef001"

# for n in range(1,4):                              ###program for inter the password
#     password=input("enter the password: ")
#     if password==correct_pass:
#        print("your passsword is correct .")
#        break
#     else:
#         print(f"your password is wrong  ,try again(your temps is {3-n}). ")  
                 