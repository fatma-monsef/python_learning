# def square_num(num):
#     return num**2


# def total_of_list(list):
#     sum=0
#     for num in list:
#         sum+=num
#     print(sum)    

# list=[1,2,3,0]
# total_of_list(list)    

# def factorial(num):
#     if num<=0:
#         return" this  number not have factorial number. "
#     elif num==1:
#         return 1
#     else:
#         return num*factorial(num-1)
    
    
# print(factorial(1))   

# def fibo(count):
#     first=0
#     next=1
#     fibo=first+next
#     print(f"{first} {next} {fibo}",end=" ")
#     for number in range(0,count):
#         first=next
#         next=fibo
#         fibo=next+first
#         print(fibo,end=" ")
        

# fibo(3)        
        
        
# def reverse_list(l):
#     for num in l[::-1]:
#         print(num,end=" ") 
  
# l=[1,2,3,4,5]        
# print(reverse_list(l))              



# def total_of_list(l):
  
#     if  len(l)==0:
#         return 0
#     else:
#         return l[0]+total_of_list(l[1:])
# lst=[1,2,3,4,5,6]    
# print(total_of_list(lst))        
 
 
# def palidrome_test(s):
  
#     if  s[0]==s[-1]:
#         return s[1:len(s)-2]
#     elif s[0]!=s[-1]:
#         return 0
# s="12321"
# is_palidrome=" is palidrome " if palidrome_test(s)!=0 else " not palidrome"
# print(is_palidrome)
 
 
          