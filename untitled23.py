def admin():
    count=0
    
    while True:
        admin1=input("password ra vard konid?")
        count+=1
        if admin1=="admin123":
            print("Access granted")
            break
        else:
            count2=3-count
            if count2>0:
                print("worng password!")
                print("remaining opportunity",count2)
            else:
                print(" Account locked")
                break
     
admin()
