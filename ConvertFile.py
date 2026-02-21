import requests
from lxml import html

# URL
url = "https://en.wikipedia.org/wiki/List_of_FIFA_World_Cup_finals"

# Your XPath
xpath = '//*[@id="mw-content-text"]/div[2]/table[4]/tbody/tr[1]/th/a'

# Send request
response = requests.get(url)
response.raise_for_status()

# Parse HTML
tree = html.fromstring(response.content)

# Extract element
result = tree.xpath(xpath)

if result:
    # Get text content
    text = result[0].text_content().strip()
    print("Extracted text:", text)
else:
    print("No result found")