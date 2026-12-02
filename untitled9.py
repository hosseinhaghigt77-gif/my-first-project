numbers=[4,9,15,23,42,56,71] 
def new_list():
     
    num=int(input("vard konid?:"))
    for i in numbers:
        if i==num:
            print("number found")
            break
    else:
            print("number notfound")
        
new_list()   
