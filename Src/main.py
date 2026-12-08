# RETAIL SHOPPING INVOICE GENERATOR

from datetime import date

print("===== RETAIL SHOPPING STORE =====")

customer = input("Customer Name: ")
n = int(input("Number of Items: "))

total = 0
invoice = "===== SHOPPING INVOICE =====\n"

invoice += "Customer: " + customer + "\n"
invoice += "Date: " + str(date.today()) + "\n"

for i in range(n):
    print("\nItem", i + 1)

    item = input("Item Name: ")
    qty = int(input("Quantity: "))
    price = float(input("Price: "))

    amount = qty * price
    total += amount

    invoice += f"{item}  {qty}  {price}  {amount}\n"

discount = float(input("Discount (%): "))
gst = float(input("GST (%): "))

discount_amount = total * discount / 100
subtotal = total - discount_amount
gst_amount = subtotal * gst / 100
final_bill = subtotal + gst_amount

invoice += "\nSubtotal: Rs. " + str(total)
invoice += "\nDiscount: Rs. " + str(discount_amount)
invoice += "\nGST: Rs. " + str(gst_amount)
invoice += "\nFinal Bill: Rs. " + str(final_bill)
invoice += "\n\nTHANK YOU! VISIT AGAIN"

with open("invoice.txt", "w") as file:
    file.write(invoice)

print("\nInvoice Generated Successfully!")
print("Final Bill: Rs.", round(final_bill, 2))
