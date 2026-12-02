students = [ 
    ("Ali", 18), 
    ("Sara", 12), 
    ("Reza", 9), 
    ("Mina", 20), 
    ("Nima", 14) 
]
def nemone(students):
    for name,scors in students:
        if scors >=15:
            print(scors)
print(nemone(students))
