from bs4 import BeautifulSoup

# Load and parse the HTML file
with open("education-research.html", "r", encoding="utf-8") as f:
    soup = BeautifulSoup(f, "html.parser")

# Locate the Research Applications section
section = soup.find("section", {"class": "section"}, string=None)
cards_div = section.find("div", {"class": "cards"})

# Create a new dataset download card
new_card = soup.new_tag("div", **{"class": "card"})

h3 = soup.new_tag("h3")
h3.string = "Smart City IoT Dataset"
new_card.append(h3)

p1 = soup.new_tag("p")
p1.string = "Download the CSV dataset collected from our Smart City IoT sensors."
new_card.append(p1)

a = soup.new_tag("a", href="smart-city-iot-dataset.csv", download="Smart_City_IoT_Dataset.csv")
a.string = "📥 Download Smart City IoT Dataset (CSV)"
new_card.append(a)

# Insert the new card into the cards section
cards_div.append(new_card)

# Save changes
with open("education-research.html", "w", encoding="utf-8") as f:
    f.write(str(soup.prettify()))

print("✅ Download link added successfully to 'education-research.html'")