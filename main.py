y=0
expence_data=[]
while(y==0):
    expence_title=input("Enter Expence Title")
    amount=input("Enter Expence Amount")
    dt=input("Enter Expence Date")
    payee=input("Enter Payee")
    #print(expence_title+" "+amount+" "+dt+" "+payee)
    expence_data.append((expence_title,amount,dt,payee))
    #print(expence_data)
    for item in expence_data:
        #print(item)
        print(item[0]+" "+item[1]+" "+item[2]+" "+item[3])
    
    y=int(input("Do you want to enter more data? press 0 for yes"))