def darvaft():
    new_list=[]
    
    for i in range(1,10):
        x=int(input("adad vard konid?:"))
        if x ==0:
            
            print("tamam shod")
            break
        new_list.append(x)
    return sum(new_list)  
print(darvaft())
        
        
        
        

