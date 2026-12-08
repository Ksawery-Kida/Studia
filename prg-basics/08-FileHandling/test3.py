
file_name = 'products.txt'
product = ""
while product != "0": 
    product = input("Enter product name (or '0' to exit): ")
    if product == "0": 
        break
    else: 
        add_product('products.txt', product, 0)  # Assuming price is 0 for simplicity

if __name__ == "__main__": 
    print(f"Products added to {file_name}.")