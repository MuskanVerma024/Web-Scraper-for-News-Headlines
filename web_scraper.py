import requests
from bs4 import BeautifulSoup

# Step 1: Request the HTML content
URL = 'https://www.thehindu.com/news/national'
response = requests.get(URL)

if response.status_code == 200:
    print("✅ Successfully fetched the webpage.")
else:
    print("❌ Failed to fetch the webpage. Status code:", response.status_code)
    exit()

# Step 2: Parse the HTML content
soup = BeautifulSoup(response.content, 'html.parser')

# Step 3: Extract news headlines (usually <h3> in Google News)
headlines = soup.find_all('h3')

# Step 4: Store headlines in a list
headline_list = [headline.text.strip() for headline in headlines if headline.text.strip()]

# Step 5: Save to a .txt file
with open("headlines.txt", "w", encoding="utf-8") as file:
    for line in headline_list:
        file.write(line + '\n')

# Final Output
print(f"✅ {len(headline_list)} headlines saved to 'headlines.txt'")
