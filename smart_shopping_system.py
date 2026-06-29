# first we to add the products like this


products = []
def add_products():
    name = input("Enter the product name:-")
    price = input("Enter the product price:-")
    category= input("Enter the product category:-")

    product = {
        "name" : name,
        "price": price,
        "category": category
    }
    products.append(product)

# now if you what to see the product

def view_products():
    if not products:
        print("product not found")
        return
    for index , product in enumerate(products , start=1):
        print(f"{index} : {product["name"]}]")
        print(f"  {product["price"]}]")
        print(f"  {product["category"]}]")
        print("-" * 30)

# now we it trime for search product

def search_products():
    name = input("Enter the product name:-").lower()
    for product in products:
        if product["name"].lower() == name:
            print("\nproduct is founded")
            print(product)


#now lets try to delete the product

def delete_product():
    name = input("Enter the Name of the product that you want to delete:-").lower()
    for product in products:
        if product["name"].lower() == name:
            products.remove(product)
            print("The product is successfully removed")
        else:
            print("the product no found")
        return


# now let's apply the discount on the product

def apply_discount():
    if not products:
        print("No Products Available")
        return

    discount = float(input("Enter Discount Percentage: "))

    discount_function = lambda price: price - (price * discount / 100)

    for product in products:
        product["price"] = discount_function(float(product["price"]))

    print("Discount Applied Successfully")

print("====== view products ======")
add_products()
print("====== view products ======")
view_products()
print("===== search the product =====")
search_products()
print("===== apply the discount on the product ======" )
apply_discount()
print("===== delete the product ====")
delete_product()