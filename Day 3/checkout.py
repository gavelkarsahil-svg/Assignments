price = float(input("Product price (Rs.): "))
quantity = int(input("Quantity: "))
coupon = input("Coupon code (press Enter to skip): ").strip().upper()

subtotal = price * quantity

discount = 0

if coupon == "NEW10":
    if subtotal >= 500:
        discount = subtotal * 0.10
        print("Coupon applied: 10% off.")
    else:
        print("NEW10 needs an order of Rs. 500 or more.")

amount = subtotal - discount

if amount >= 499:
    delivery = 0
else:
    delivery = 40

free_gifts = quantity // 3

to_pay = amount + delivery

print("--------------------------------")
print("Subtotal  : Rs.", round(subtotal, 2))
print("Discount  : Rs.", round(discount, 2))
print("Delivery  : Rs.", delivery)
print("Free gifts:", free_gifts)
print("--------------------------------")
print("To pay    : Rs.", round(to_pay, 2))
