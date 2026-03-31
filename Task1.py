a=[10,20,30,40,50]
#sum
total=0
for i in a:
    total=total+i
print("sum=",total)

#average
avg=total/len(a)
print("average=",avg)

#maximum
max=0
for i in a:
    if(i>max):
        max=i
print("maximum=",max)

