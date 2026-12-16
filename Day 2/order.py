customer_name = input("Enter your name: ")
city = input("Enter your city: ")
pincode = input("Enter your pincode: ")
product = "Cotton T-Shirt"
price = 499.0
quantity = 2
is_express = False
total = price * quantity

print("----------------------------------")
print("PyKart Order Summary")
print("----------------------------------")

print("Customer :", customer_name)
print("City     :", city)
print("Pincode  :", pincode)
print("Product  :", product)
print("Price    :", price)
print("Quantity :", quantity)
print("Express  :", is_express)
print("Total    :", total)
print("----------------------------------")

print("Type of pincode:", type(pincode))
print("Type of total  :", type(total))

# Pincode is stored as a string because it is an identification code,
# not a number used for mathematical calculations.
