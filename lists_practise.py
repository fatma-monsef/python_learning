# mylist = [1,2,3,4,5,2,3,1]                             ##unique element in list
# uniquelist=[]
# sum=0
# for element in mylist:
#     sum+=element
#     if mylist.count(element)==1:
#         uniquelist.append(element)
# print(uniquelist)        
# print(sum)



# mylist = [1,2,3,4,5,2,3,1]                            
# for element in mylist:
#    if element==3:
#        mylist.remove(element)                ###remove all 3
       
# print(mylist)      

 
   
# mylist=input("please enter the elements: ").split()
# small_num=mylist[0]
# large_num=mylist[0]
# for num in mylist:
#     if num>=large_num:               ###small and larg element in list
#         large_num=num
#     elif num<=small_num:
#         small_num=num
# print(f"the small number {small_num} and larg number {large_num}")     



# data=input("enter the elements : ") 
# mylist=list(set(map(int,data.split())))   ###remove the repeat elements.
# print(mylist)

# list1=[1,2,3,4]
# list2=[5,6,7,8]
# list1.extend(list2)
# print(list1)  


# data=input("enter the element : ")
# mylist=list(map(int,data.split()))
# largest=mylist[0]
# second_large=mylist[0]
# for n in range(0,len(mylist)):
#     if largest<mylist[n]:                    ####program for secend large element. 
#         second_large=largest
#         largest=mylist[n]
        
#     else:
#         if second_large<mylist[n]:
#             second_large=mylist[n] 
          
         
# print(second_large)      