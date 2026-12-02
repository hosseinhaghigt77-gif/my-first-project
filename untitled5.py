def scors_student():
    scores=[15,18,12,20,16,14,19]
    total=0
    for i in scores:
        total+=i
    
    averge=total / len(scores)    
    
    print(total)
    print(averge)   
print(scors_student())

