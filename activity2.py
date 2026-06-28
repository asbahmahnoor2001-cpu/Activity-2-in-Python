#celsius to farenheit
celsius=float(input("Enter the temperature in celsius: "))
farenheit= (celsius*9/5)+32
print("Temperature in celsius",celsius)
print("Temperature in farenheit",farenheit)

#age to month
#declare a variable
age= float(input("enter your age:"))
#convert year to month
month=age*12
#print the result
print("Month is:",month)

#area of trapezium
b1=float(input("Enter b1: "))
b2=float(input("Enter b2: "))
h=float(input("Enter height: "))
t=((b1+b2)*h)/2
print("Area of trapezium:",t)

#shopping bill calculator
customer_name=input("Customer name: ")
customer_id=input("Customer ID: ")
purchase_amount=int(input("Purchase amount: "))
active_customer= True
shipping_charge=float(input("Shipping charge:"))

#total bill
total_bill=purchase_amount+shipping_charge
print("\n ====Shipping Bill====")
print("Customer Name: ",customer_name)
print("Customer ID: ",customer_id)
print("Purchase Amount: ",purchase_amount)
print("Shipping Charge: ",shipping_charge)
print("The total bill is: ",total_bill)
