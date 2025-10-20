from pyscript import display 

#String
restaurant_name="Alatcha"
owner="Alexandria Garcia"

#Int
year_since= 2022

#Float
tax_rate= 0.08

#Boolean 
delivery= True 
dine_in= True 
take_out= False

#List
product_names= ["Matcha Latte", "Iced Matcha Latte", "Matcha Frappe","Matcha Cold Brew", "Matcha Espresso Fusion", "Matcha Lemonade", "Matcha Milk Tea", "Matcha Smoothie", "Matcha Affogato", "Matcha Hot Chocolate", "Matcha Americano", "Matcha Float", "Matcha Tonic" ,"Matcha Chai Latte" ,"Coconut Matcha Latte", "Matcha Vanilla Bean Shake", "Honey Matcha Iced Tea", "Strawberry Matcha Latte","Matcha Macchiato", "Roasted Matcha (Hojicha) Latte" ]

#Tuple
business_hours= ("11:00AM", "10:00PM")

#Dictionary
menu={
    "Matcha Latte" : 155,
    "Iced Matcha Latte" : 170,
    "Matcha Frappe" : 180, 
    "Matcha Cold Brew" : 120, 
    "Matcha Espresso Fusion" : 115,
    "Matcha Lemonade" : 120,
    "Matcha Milk Tea" : 120,
    "Matcha Smoothie" : 120,
    "Matcha Affogato" : 120,
    "Matcha Hot Chocolate" : 120,
    "Matcha Americano" : 125,
    "Matcha Float" : 115,
    "Matcha Tonic" : 120,
    "Matcha Chai Latte" : 115,
    "Coconut Matcha Latte" : 120,
    "Matcha Vanilla Bean Shake" : 130,
    "Honey Matcha Iced Tea" : 125,
    "Strawberry Matcha Latte" : 125,
    "Matcha Macchiato" : 120,
    "Roasted Matcha (Hojicha) Latte" : 115,



}

#Set
common_allergens={"Gluten", "Dairy", "Nuts"}

#when we combine a string and a number

display(restaurant_name, target="name1")
display(f"Owner: {owner}", target="owner")
display(f"Since: {year_since}", target="since")

display(f"Menu Pricelist:", target="heading1")

display(product_names[0], target="prod1")
display(f"P{menu['Matcha Latte']:.2f}", target="price1")

display(product_names[1], target="prod2")
display(f"P{menu['Iced Matcha Latte']:.2f}", target="price2")

display(product_names[2], target="prod3")
display(f"P{menu['Matcha Frappe']:.2f}", target="price3")

display(product_names[3], target="prod4")
display(f"P{menu['Matcha Cold Brew']:.2f}", target="price4")

display(product_names[4], target="prod5")
display(f"P{menu['Matcha Espresso Fusion']:.2f}", target="price5")

display(product_names[5], target="prod6")
display(f"P{menu['Matcha Lemonade']:.2f}", target="price6")

display(product_names[6], target="prod7")
display(f"P{menu['Matcha Milk Tea']:.2f}", target="price7")

display(product_names[7], target="prod8")
display(f"P{menu['Matcha Smoothie']:.2f}", target="price8")

display(product_names[8], target="prod9")
display(f"P{menu['Matcha Affogato']:.2f}", target="price9")

display(product_names[9], target="prod10")
display(f"P{menu['Matcha Hot Chocolate']:.2f}", target="price10")

display(product_names[10], target="prod11")
display(f"P{menu['Matcha Americano']:.2f}", target="price11")

display(product_names[11], target="prod12")
display(f"P{menu['Matcha Float']:.2f}", target="price12")

display(product_names[12], target="prod13")
display(f"P{menu['Matcha Tonic']:.2f}", target="price13")

display(product_names[13], target="prod14")
display(f"P{menu['Matcha Chai Latte']:.2f}", target="price14")

display(product_names[14], target="prod15")
display(f"P{menu['Coconut Matcha Latte']:.2f}", target="price15")

display(product_names[15], target="prod16")
display(f"P{menu['Matcha Vanilla Bean Shake']:.2f}", target="price16")

display(product_names[16], target="prod17")
display(f"P{menu['Honey Matcha Iced Tea']:.2f}", target="price17")

display(product_names[17], target="prod18")
display(f"P{menu['Strawberry Matcha Latte']:.2f}", target="price18")

display(product_names[18], target="prod19")
display(f"P{menu['Matcha Macchiato']:.2f}", target="price19")

display(product_names[19], target="prod20")
display(f"P{menu['Roasted Matcha (Hojicha) Latte']:.2f}", target="price20")




























