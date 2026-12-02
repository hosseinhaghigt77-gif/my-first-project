def modavem_adad():
    total=0
    
    while True :
        num=int(input("123adad badi ravard konid?:"))
        total+=num
        if num ==0:
            break
    return total
            
print(modavem_adad())





def modavem_adad1():
    total=0
    num=int(input("adad badi ravard konid?:"))
    while num !=0:
        total += num
        num=int(input("adad badi ravard konid?:"))
           
    return total
            
print(modavem_adad1())
