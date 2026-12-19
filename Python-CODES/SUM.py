list1=[[1,20,3],[40,5,9],[7,800,900]]
print(list1)
#row wise sum
for i in range (0,3):
    high=[i][0]
    loc=0
    for j in range (0,3):
     if list1[i][j]>high:
      high=list1[i][j]
      loc=j
    print ("High in row is ",high,"at",loc)
    #col wise sum
for j in range (0,3):
    high=[i][0]
    loc=0
    for i in range (0,3):
     if list1[i][j]>high:
      high=list1[i][j]
      loc=i
    print ("High in column is ",high,"at",loc)
#sum of primary diagonal 
sum=0
for i in range (0,3):
    sum=sum+list1[i][i]
print("Sum of primary diagonal",sum)
#sum of secondary diagonal 
sum=0
n=len(list1)
for i in range (0,3):
    sum=sum+list1[i][n-1-i]
print("Sum of secondary diagonal",sum)









