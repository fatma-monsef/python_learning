def num_of_capital_and_small_char(s:str):
    count_small=0
    count_capital=0
    for c in s:
        
        if c.islower():
            count_small+=1
        elif c.isupper():
            count_capital+=1
        
                
    print(f" capital chars count is {count_capital} and small  chars count is {count_small}")       
    
   
   
   
   

num_of_capital_and_small_char("H00llo")    
    
    
          
