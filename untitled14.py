products = [ 
    ("Laptop", 50000, 2), 
    ("Mouse", 800, 3), 
    ("Keyboard", 1500, 2), 
    ("Monitor", 12000, 1) 
]
def mohasebe(products):
    total=0
    for name,price,quantity in products:
        new_total=price*quantity
        print(f"name{name},price{price},*quantity{quantity}={new_total}")
        total+=new_total
        print(f"final total:{total}")
print(mohasebe(products))        
        