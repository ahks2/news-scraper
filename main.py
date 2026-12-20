from selenium import webdriver
from selenium.webdriver.firefox.service import Service

###---------------###

firefox_driver = r"C:\Users\RYCOM10818\Downloads\Compressed\geckodriver.exe"
service = Service(executable_path=firefox_driver)
driver = webdriver.Firefox(service=service)

###---------------###

driver.get("https://par30games.net/")
news = {}
for a in range(1,5):
    targets = driver.find_element("xpath",f'/html/body/div[2]/main/div[4]/div[1]/aside/section[3]/ul/li[{a}]/a')
    title = targets.get_attribute("title")
    date = driver.find_element("xpath",f'/html/body/div[2]/main/div[4]/div[1]/aside/section[3]/ul/li[{a}]/a/span').text
    news[date]= title

print(news)
