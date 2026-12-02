def hads():
    admin=13
    while True:
        admin1=int(input("adad 1 ta 20 hads bezanid?"))
        if admin1 < admin:
            print("too low")
        elif admin1 > admin:
            print("too high")
        else:
            print("Correct!")
            break
        
    return admin1
        
        

print(hads())
