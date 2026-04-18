import requests
from bs4 import BeautifulSoup

sites = []

def add_site():
    url = input("URL: ")
    sites.append(url)

def clear_sites():
    sites.clear()
    print("Очищено")

def search():
    word = input("Слово: ").lower()
    results = []

    for url in sites:
        try:
            r = requests.get(url, timeout=5)
            text = BeautifulSoup(r.text, "html.parser").get_text().lower()
            count = text.count(word)
        except:
            count = 0

        results.append((url, count))

    results.sort(key=lambda x: x[1], reverse=True)

    for url, count in results:
        print(url, "-", count)

while True:
    print("\n1.Додати 2.Очистити 3.Пошук 4.Вихід")
    c = input("-> ")

    if c == "1":
        add_site()
    elif c == "2":
        clear_sites()
    elif c == "3":
        search()
    elif c == "4":
        break