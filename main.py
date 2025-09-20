import pprint
import requests
import bs4

KEYWORDS = ['дизайн', 'фото', 'web', 'python']

response = requests.get('https://habr.com/ru/all/')
soup = bs4.BeautifulSoup(response.text, features='lxml')

article_div = soup.select_one('div.tm-articles-list')

articles = article_div.select('article.tm-articles-list__item')
#print(articles)

for article in articles:
    title = article.select_one('a.tm-title__link').text
    time = article.select_one('time')['title']
    link = 'https://habr.com/ru/all/' + article.select_one('a.tm-title__link')['href']
    text = article.select_one('div.article-formatted-body article-formatted-body article-formatted-body_version-2').text
    print(text)
    for word in text:
        if word in KEYWORDS:
            print(f'Название статьи: {title} / Дата публикации: {time} / Ссылка: {link}')
        else:
            print('Статья с такими словами не обнаружена')

      



'''

response = requests.get('https://habr.com/ru/articles/')
text = response.text

soup = bs4.BeautifulSoup(text, features='html.parser')
articles = soup.find_all('article', class_='tm-articles-list__item')
#print(articles)

for article in articles:
    previews = article.find_all('div', class_='tm-article-snippet')
    preview = set(previews.find('div', class_='article-formatted-body article-formatted-body article-formatted-body_version-2').text for preview in previews)
    date = article.find('time').text
    title = article.find('a', class_='tm-article-snippet__title-link')
    #span_title = title.find('span').text
    #print(span_title)
    #print(date)
    print(previews)

    #if KEYWORDS & previews:
        #href = title['href']
        #result = f'Название татьи => {span_title} / Дата статьи {date} / Ссылка {'https://habr.com' + href}'
        #print(result)  
 '''