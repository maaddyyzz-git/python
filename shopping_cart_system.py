shop_cluez = {
    "Samsung F54 5G" : 25000,
    "Samsung S23 5G" : 85000,
    "iphone 15"      : 95000,
    "iphone 16 Pro"  : 150000,
    "Iqoo Neo 7"     : 35000
}

print(shop_cluez["Samsung F54 5G"])

shop_cluez.update({"Iqoo Neo 10" : 30000})

shop_cluez.update({"Samsung S25 Ultra" : 100000})

print("Total bill is :\t" ,sum(shop_cluez.values()))

discount_product={}

for product,price in shop_cluez.items():
    if price > 75000:
        discount_product[product] = price
print(shop_cluez)
print("Discount applied :\t" ,discount_product)
