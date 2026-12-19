list1=[[0," ",0]for i in range (10)]
for i in range (0,10):
 list1[i][0]=int(input("Pid"))
 list1[i][1]= (input("Pname"))
 list1[i][2]=int(input("Qty"))
low_qty=list1[0][2]
loc=0
for i in range (0,10):
    if list1[i][2]<low_qty:
     low_qty=list1[i][2]
     loc=i
print ("Data of product having lowest quantity")
print("Pid",list1[loc][0])
print("Pname",list1[loc][1])
print("Quantity",list1[loc][2])
