students = [ 
    ("Ali", 22, 18), 
    ("Sara", 20, 15), 
    ("Reza", 23, 9), 
    ("Mina", 21, 20), 
    ("Nima", 19, 12), 
    ("Amir", 24, 7) 
]


def modiriat(students):
    
    for name,age,score in students:
        print(f"name : {name} , age : {age} , score : {score}")
            
    for name,age,score in students:
        if score <=10:
            print(score,name)
    total=0
    for name,age,score in students:
        total+=score
    avege=total/len(students)
    print("avege:" , avege)
    
    
    new_score=students[0][2]
    new_name=students[0][0]
    for student in students:
        if student[2] > new_score:
            new_score=student[2]
            new_name=student[0]
    print("tap level:" , new_name,new_score)


    for name,age,score in students:
        if score >avege:
            print(name,score)
            
            
        
         
        
print(modiriat(students))        
