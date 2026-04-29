from bs4 import BeautifulSoup as bs 
import requests 
url="https://www.scrapethissite.com/pages/simple/"
response=requests.get(url)
#print(response)
soup=bs(response.text)
# type(soup)
# print(soup.find('title').text)
data=soup.find_all('div',class_="col-md-4 country")
# print(data[:2]) 
# country_1=data[0]
country_list=[]
for country_1 in data:
    country_name=country_1.find('h3',class_="country-name").text.strip()
    # print(country_name)
    country_capital=country_1.find('span',class_="country-capital").text
    # print(country_capital)
    country_population=country_1.find('span',class_="country-population").text
    # print(country_population)
    country_area=country_1.find('span',class_="country-area").text
    # print(country_area)
    country_list.append((country_name,country_capital,country_population,country_area))
#print(country_list)
'''using file operation to create a csv file'''
'''csvfiling.py'''