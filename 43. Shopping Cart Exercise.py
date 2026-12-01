print("WELCOME TO OUR PRICEBEST STORE! \n*****************************")

item = input("What item are you purchasing? ")
price = input(f"what is the price of {item}? $ " )
quantity = input(f"How many {item} are you buying? ")
total = float(price)* float(quantity)
                             

print(f"Added {quantity} {item}(s) to shopping card. \nSubtotal: ${total}")
