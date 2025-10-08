def primary_nums(n:int):
   
    for num in range(2,n+1):
        is_primary=True
        for number in range(2,num//2+1):
            if num%number==0:
                is_primary=False
                break
        if is_primary==True:
              print(num)    
            
            
        
primary_nums(20)        