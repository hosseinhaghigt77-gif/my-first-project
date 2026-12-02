def lists():
    numbers=[12,7,25,18,3,40,11,8]
    count=0
    new_numbers=[]
    for i in numbers:
        if i %2==0:
            count+=1
            new_numbers.append(i)
    print(new_numbers) 
    print(count)
print(lists())            
 
         
            

