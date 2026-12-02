users = [ 
    (1, "ali", "active"), 
    (2, "sara", "inactive"), 
    (3, "reza", "active"), 
    (4, "mina", "inactive"), 
    (5, "nima", "active") 
]
def gostego(users):
    x=input("nam vard konid?:").lower()
    for number,name,active in users:
        if name ==x:
            print(f"ID:{number},status:{active}")
print(gostego(users))            
            

