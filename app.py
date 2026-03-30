from flask import Flask, request, jsonify
import requests
from bs4 import BeautifulSoup

app = Flask(__name__)

@app.route('/')
def home():
    return "Price Tracker API Running 🚀"

@app.route('/scrape', methods=['POST'])
def scrape():
    url = request.json['url']
    price = scrape_price(url)
    return jsonify({"price": price})

def scrape_price(url):
    try:
        res = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
        soup = BeautifulSoup(res.text, 'html.parser')

        # ⚠️ Customize per site (example)
        price_tag = soup.find('span', {'class': 'price'})
        return price_tag.text.strip() if price_tag else "N/A"

    except Exception as e:
        return "N/A"

if __name__ == '__main__':
    app.run()