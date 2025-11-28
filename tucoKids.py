import requests
from bs4 import BeautifulSoup
import csv

url = "https://tucokids.com/collections/dull-skin-lose"

response = requests.get(url)


if response.status_code == 200:
    print("Successfully fetched the page!")

    soup = BeautifulSoup(response.content, "html.parser")

    with open('tuco_kids_products.csv', mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)

        # Write the header row
        writer.writerow(['Product Name', 'Product Detail', 'Rating', 'Review Count', 'Current Selling Price', 'MRP'])

        # Find all the product containers
        product_list = soup.find_all('div', class_='product-tab-collection-list')  

        for product in product_list:
            # Extract Product Name
            product_name = product.find('h2', class_='product-tab-collection-list-head')
            product_name_text = product_name.text.strip() if product_name else "N/A"
            
            # Extract Product Detail (Description)
            product_detail = product.find('div', class_='our-bestseller-collection-list-desc')
            product_detail_text = product_detail.text.strip() if product_detail else "N/A"
            
            # Extract Rating
            rating = product.find('span', class_='rate-no')
            rating_text = rating.text.strip() if rating else "No Rating"
            
            # Extract Review Count
            review_count = product.find('div', class_='cutomer-rating-no')
            review_count_text = review_count.text.strip() if review_count else "0 Reviews"
            
            # Extract Current Selling Price
            current_price = product.find('span', class_='discounted-price')
            current_price_text = current_price.text.strip() if current_price else "N/A"
            
            # Extract MRP (Original Price)
            mrp = product.find('span', class_='original-price')
            mrp_text = mrp.text.strip() if mrp else "N/A"

            # Write the product data to the CSV file
            writer.writerow([product_name_text, product_detail_text, rating_text, review_count_text, current_price_text, mrp_text])

    print("Data has been written to 'tuco_kids_products.csv'")
else:
    print(f"Failed to retrieve the page. Status code: {response.status_code}")

