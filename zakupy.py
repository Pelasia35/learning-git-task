zakupy = {
    "piekarnia": ["chleb", "bułki", "pączek"],
    "warzywniak": ["marchew", "seler", "rukola"]
    }
total = 0
print("Lista zakupów")
for key, values in zakupy.items():
    key = key.capitalize()
    values = [value.capitalize() for value in values]
    print("Idę do", key, ",", "kupuję tam:", values, ".")
    total += len(values)
print("W sumię kupuję", total, "produktów", ".")
print("nowa zmiana 1")
print("nowa zmiana 2")
print("Pozdrowienia dla mentora")