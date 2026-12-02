def s3():
    
   start=int(input("adad shroh vard kon?:"))
   stop=int(input("adad stop vard kone?:"))
   step=int(input("adad step vard kon?:"))
  
   while start < stop:
        print(start)
        start+=step    
   return start
print(s3())
     