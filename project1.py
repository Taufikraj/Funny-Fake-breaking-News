Menu = {
    'pizzas': 80,
    'Burger' :40, 
    'Pasta' : 60, 
    'salad' : 80,
    'cofee' : 60,
    
}
print("Welcome to Taufik's Resturant")
print("pizzas: Rs 80\n Burger: Rs 40\n Pasta: Rs 60\n salad: Rs 80\n cofee: Rs 60")

order_total=0

item_1=input("Enter the name of item you want to order: ") 

if item_1 in Menu:
 order_total += Menu[item_1] #0+50
 print(f"Your item {item_1} has been added to your order")


else:
 print(f"ordered item{item_1} is not available yet")

another_order = input("Do you want to add another item? (Yes/No) ")
if another_order == "Yes":
 item_2 =input("enter the name of second item = ")
 if item_2 in Menu:
  order_total += Menu[item_2]
  print(f"Item {item_2} has been added to order")
 else:
  print(f"ordered item{item_1} is not available! ")

print(f"The total amount of items to pay is {order_total}")    
