zakupy = {
    "Piekarnia": ["Chleb", "Bułki", "Pączek"],
    "Warzywniak": ["Marchew", "Seler", "Rukola"]
    }
total = 0
print("Lista zakupów")
for key, values in zakupy.items():
    print("Idę do", key, ",", "kupuję tu następujące rzeczy:", values, ".")
for produkt in zakupy:
    total += len(zakupy[produkt])
print("W sumię kupuję", total, "produktów", ".")