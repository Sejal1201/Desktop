print("==============================================")
print("          DATA CONVERSION UTILITY")
print("==============================================")

product_name = input("Enter Product Name: ")
price = input("Enter Price: ")
quantity = input("Enter Quantity: ")

price = float(price)
quantity = int(quantity)

total_price = price * quantity

amount_str = str(total_price)

print("\n----------------------------------------------")
print("           TYPE CASTING SUMMARY")
print("----------------------------------------------")

print("Variable        Value          Python Type")
print("----------------------------------------------")
print("product_name   ", product_name, "       ", type(product_name))
print("price          ", price, "      ", type(price))
print("quantity       ", quantity, "              ", type(quantity))
print("total_price    ", total_price, "       ", type(total_price))
print("amount_str     ", amount_str, "       ", type(amount_str))
print("----------------------------------------------")

print("\n==============================================")
print("                 TAX INVOICE")
print("==============================================")
print('----------------------------------------------')
print("Product Name   :", product_name)
print("Price per Unit : Rs.", price)
print("Quantity       :", quantity)
print('----------------------------------------------')
print("Invoice Total  : Rs.", total_price)
print("==============================================")