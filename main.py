y=0
expence_data=[]
while(y==0):
    print("Options \n 1) For Insert \n 2) For Display \n 3) Delete \n 4)For Update")
    opt=int(input("Enter your option"))
    if(opt==1):
        expence_title=input("Enter Expence Title")
        amount=input("Enter Expence Amount")
        dt=input("Enter Expence Date")
        payee=input("Enter Payee")
        #print(expence_title+" "+amount+" "+dt+" "+payee)
        expence_data.append((expence_title,amount,dt,payee))
    if(opt==2):
        #print(expence_data)
        for item in expence_data:
            #print(item)
            print(item[0]+" "+item[1]+" "+item[2]+" "+item[3])
    if(opt==3):
        print("Delete Working")
    if(opt==4):
        print("Update Working")
    
    y=int(input("Do you want to enter more data? press 0 for yes"))