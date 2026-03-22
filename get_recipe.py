import requests
from bs4 import BeautifulSoup
import time
from recipe_scrapers import scrape_html
import scrape_schema_recipe

recipe_urls = [['https://www.kitchensanctuary.com/2017/10/one-pot-creamy-tomato-chorizo-rigatoni/?utm_medium=social&utm_source=pinterest&utm_campaign=tailwind_tribes&utm_content=tribes', 'https://www.kitchensanctuary.com/2017/10/one-pot-creamy-tomato-chorizo-rigatoni/?utm_medium=social&utm_source=pinterest&utm_campaign=tailwind_tribes&utm_content=tribes'], ['https://www.kitchensanctuary.com/2017/10/one-pot-creamy-tomato-chorizo-rigatoni/?utm_medium=social&utm_source=pinterest&utm_campaign=tailwind_tribes&utm_content=tribes', 'https://www.kitchensanctuary.com/2017/10/one-pot-creamy-tomato-chorizo-rigatoni/?utm_medium=social&utm_source=pinterest&utm_campaign=tailwind_tribes&utm_content=tribes'], ['https://thenovicechefblog.com/chinese-bbq-pork-char-siu/', 'https://thenovicechefblog.com/chinese-bbq-pork-char-siu/'], ['https://thenovicechefblog.com/chinese-bbq-pork-char-siu/', 'https://thenovicechefblog.com/chinese-bbq-pork-char-siu/'], ['https://muchbutter.com/korean-popcorn-chicken/', 'https://muchbutter.com/korean-popcorn-chicken/'], ['https://muchbutter.com/korean-popcorn-chicken/', 'https://muchbutter.com/korean-popcorn-chicken/'], ['https://www.goodmoodfood.news/p/summer-bowl-with-hot-honey-halloumi', 'https://www.goodmoodfood.news/p/summer-bowl-with-hot-honey-halloumi'], ['https://www.goodmoodfood.news/p/summer-bowl-with-hot-honey-halloumi', 'https://www.goodmoodfood.news/p/summer-bowl-with-hot-honey-halloumi'], ['https://www.orchidsandsweettea.com/spicy-gochujang-chicken-tenders/', 'https://www.orchidsandsweettea.com/spicy-gochujang-chicken-tenders/'], ['https://www.orchidsandsweettea.com/spicy-gochujang-chicken-tenders/', 'https://www.orchidsandsweettea.com/spicy-gochujang-chicken-tenders/'], ['https://pupswithchopsticks.com/grilled-chicken-skewers/', 'https://pupswithchopsticks.com/grilled-chicken-skewers/'], ['https://pupswithchopsticks.com/grilled-chicken-skewers/', 'https://pupswithchopsticks.com/grilled-chicken-skewers/'], ['https://shortgirltallorder.com/tuscan-marry-me-butter-beans', 'https://shortgirltallorder.com/tuscan-marry-me-butter-beans'], ['https://shortgirltallorder.com/tuscan-marry-me-butter-beans', 'https://shortgirltallorder.com/tuscan-marry-me-butter-beans'], [], [], ['https://pinchofyum.com/big-yummy-italian-salad', 'https://pinchofyum.com/big-yummy-italian-salad'], ['https://pinchofyum.com/big-yummy-italian-salad', 'https://pinchofyum.com/big-yummy-italian-salad'], ['https://i.pinimg.com/originals/4c/69/82/4c698264bddd926b5fb5cfdc8cc90750.jpg'], ['https://i.pinimg.com/originals/4c/69/82/4c698264bddd926b5fb5cfdc8cc90750.jpg']]
for url in recipe_urls:
    url = url[0]

    recipe_list = scrape_schema_recipe.scrape_url(url, python_objects=True)
    print(len(recipe_list))
    recipe = recipe_list[0]

    print(recipe)
    # Name of the recipe
    print(recipe['name'])

    # List of the Ingredients
    print(recipe['recipeIngredient'])

    # List of the Instructions
    print(recipe['recipeInstructions'])

# def scrape_recipe(url):
#     # Websites often block bots because they don’t send the same headers that a normal browser would. You can use the requests library (or your Selenium setup) and send headers that mimic real browser behavior.
#     headers = {
#     'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
#     'Accept-Language': 'en-US,en;q=0.9',
#     'Accept-Encoding': 'gzip, deflate, br',
#     'Connection': 'keep-alive',
#     }

#     response = requests.get(url)
#     soup = BeautifulSoup(response.content, 'html.parser')

#     # Assuming the recipe is within specific tags (this depends on the website's structure)
#     # Check if the 'h1' tag is found
#     title_tag = soup.find('h1')
#     if title_tag:
#         title = title_tag.text
#         subtitle = soup.find('h2').text
#         ingredients = [ingredient.text for ingredient in soup.find_all(class_='wprm-recipe-ingredient')]
#         instructions = [step.text for step in soup.find_all(class_='wprm-recipe-instructions')]
#     else:
#         title = "Title not found"
#         subtitle = "Subtitle not found"
#         ingredients = []
#         instructions = []
    
#     time.sleep(3)  # Sleep for 3 seconds between requests

#     # if ingredients == []:
#     #     ingredients = [ingredient.text for ingredient in soup.find('h4').text]
#     #     instructions = [step.text for step in soup.find('h4').text]

#     return {
#         'title': title,
#         'subtitle': subtitle,
#         'ingredients': ingredients,
#         'instructions': instructions
#     }

# # Example
# recipe_urls = [['https://www.kitchensanctuary.com/2017/10/one-pot-creamy-tomato-chorizo-rigatoni/?utm_medium=social&utm_source=pinterest&utm_campaign=tailwind_tribes&utm_content=tribes', 'https://www.kitchensanctuary.com/2017/10/one-pot-creamy-tomato-chorizo-rigatoni/?utm_medium=social&utm_source=pinterest&utm_campaign=tailwind_tribes&utm_content=tribes'], ['https://www.kitchensanctuary.com/2017/10/one-pot-creamy-tomato-chorizo-rigatoni/?utm_medium=social&utm_source=pinterest&utm_campaign=tailwind_tribes&utm_content=tribes', 'https://www.kitchensanctuary.com/2017/10/one-pot-creamy-tomato-chorizo-rigatoni/?utm_medium=social&utm_source=pinterest&utm_campaign=tailwind_tribes&utm_content=tribes'], ['https://thenovicechefblog.com/chinese-bbq-pork-char-siu/', 'https://thenovicechefblog.com/chinese-bbq-pork-char-siu/'], ['https://thenovicechefblog.com/chinese-bbq-pork-char-siu/', 'https://thenovicechefblog.com/chinese-bbq-pork-char-siu/'], ['https://muchbutter.com/korean-popcorn-chicken/', 'https://muchbutter.com/korean-popcorn-chicken/'], ['https://muchbutter.com/korean-popcorn-chicken/', 'https://muchbutter.com/korean-popcorn-chicken/'], ['https://www.goodmoodfood.news/p/summer-bowl-with-hot-honey-halloumi', 'https://www.goodmoodfood.news/p/summer-bowl-with-hot-honey-halloumi'], ['https://www.goodmoodfood.news/p/summer-bowl-with-hot-honey-halloumi', 'https://www.goodmoodfood.news/p/summer-bowl-with-hot-honey-halloumi'], ['https://www.orchidsandsweettea.com/spicy-gochujang-chicken-tenders/', 'https://www.orchidsandsweettea.com/spicy-gochujang-chicken-tenders/'], ['https://www.orchidsandsweettea.com/spicy-gochujang-chicken-tenders/', 'https://www.orchidsandsweettea.com/spicy-gochujang-chicken-tenders/'], ['https://pupswithchopsticks.com/grilled-chicken-skewers/', 'https://pupswithchopsticks.com/grilled-chicken-skewers/'], ['https://pupswithchopsticks.com/grilled-chicken-skewers/', 'https://pupswithchopsticks.com/grilled-chicken-skewers/'], ['https://shortgirltallorder.com/tuscan-marry-me-butter-beans', 'https://shortgirltallorder.com/tuscan-marry-me-butter-beans'], ['https://shortgirltallorder.com/tuscan-marry-me-butter-beans', 'https://shortgirltallorder.com/tuscan-marry-me-butter-beans'], [], [], ['https://pinchofyum.com/big-yummy-italian-salad', 'https://pinchofyum.com/big-yummy-italian-salad'], ['https://pinchofyum.com/big-yummy-italian-salad', 'https://pinchofyum.com/big-yummy-italian-salad'], ['https://i.pinimg.com/originals/4c/69/82/4c698264bddd926b5fb5cfdc8cc90750.jpg'], ['https://i.pinimg.com/originals/4c/69/82/4c698264bddd926b5fb5cfdc8cc90750.jpg']]
# for recipe_list in recipe_urls:
#     recipe_url = recipe_list[0] # don't actually need multiple of the same website... maybe add in a remove duplicates somewhere?
#     recipe_data = scrape_recipe(recipe_url)
#     print(recipe_data)

# # give the url as a string, it can be url from any site listed below
# url = "https://www.allrecipes.com/recipe/158968/spinach-and-feta-turkey-burgers/"
# html = requests.get(url).content

# scraper = scrape_html(html=html, org_url=url)

# print(scraper)

# scraper.title()
# scraper.total_time()
# scraper.yields()
# scraper.ingredients()
# scraper.instructions()  # or alternatively for results as a Python list: scraper.instructions_list()
# scraper.image()
# scraper.host()
# scraper.links()
# scraper.nutrients()  # if available

# print(scraper.title)

# for recipe_list in recipe_urls:
#     recipe_url = recipe_list[0] # don't actually need multiple of the same website... maybe add in a remove duplicates somewhere?
#     html = requests.get(recipe_url).content

#     scraper = scrape_html(html=html, org_url=recipe_url, wild_mode=True)
#     print(scraper)