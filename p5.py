print("---- Invoice ----")
def print_invoice(item, price, quantity, currency="UZS"):
    print(f'Item     : {item}')
    print(f'Price    : {price} {currency}')
    print(f'Quantity : {quantity}')
    print(f'Total : {price * quantity} {currency}')
#print_invoice("Notebook", 15000, 3)
print_invoice("Motorcycle", 3500, 10, "USD")