tomatoes = [200, 300, 250, 400]
print("Tomatoes prices:", tomatoes)
print("First price:" , tomatoes[0])

# Topic 1: Lists - basket of prices
print("Last price:", tomatoes[-1])
tomatoes.append(600)
print("After adding 600:", tomatoes)
print('How many prices:", len{tomatoes})


  # Topic 2: turples = sealed basket
  market_days = ("Monday", "Wednesday", "Friday")
  print{"Market days:", market_days}
 print{"First market day:", market_days[0]}   
print{"How many market days:", len{market_days}}


# Topic 3: Dictionaries - market record book
product = {"name": "tomatoes", "price": 500, "quantity": 20}
print("Product:", product)
print("Product name:", product["name"])
print("Product price:", product["price"])


# Topic 4: Sets - no double items
items = {"tomatoes", "pepper", "tomatoes", "onions", "pepper"}
print("Items without double:", items)
print("How many different items:", len(items))


# Topic 5: Strings - words in quotes
shop_name = "Hilltop Business"
print("Shop name:", shop_name)
print("First letter:",shop_name[0])
print("How many letter:', len(shop_name))
print("Big letters:", shop_name.upper())

 # Topic 6: For Loop - repeat for each item
numbers = [10, 20, 30]
for number in numbers:
    print(number + 5)     
