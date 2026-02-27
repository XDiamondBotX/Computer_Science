rates=[(12, "Child"), (19, "Teen"), (59, "Adult")]
age=input("Enter an Age:")
if age.isdigit():
    ()
else:
    print("No rate available")
    age=int(age)
#print(type(age))
#if age<=rates[0][0]:
 #   print(rates[1])
#else:
#    print("No")
if 0<age<=rates[0][0]:
    print(rates[0][1])
if rates[0][0]<age<=rates[1][0]:
    print(rates[1][1])
if rates[1][0]<age<=rates[2][0]:
    print(rates[2][1])
if age>rates[2][0]:
    print("Senior")
