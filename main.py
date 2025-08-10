import requests
from bs4 import BeautifulSoup
URL = "https://web.archive.org/web/20200518073855/https://www.empireonline.com/movies/features/best-movies-2/"
response=requests.get(url=URL)
soup=BeautifulSoup(response.text,"html.parser")
movie_tags=soup.find_all(name="h3",class_="title")
# for movies in range(len(movie_tags)-1,-1,-1):
#     movie_names=movie_tags[movies].getText()
movie_names=[movie_tags[movies].getText()+ "\n" for movies in range(len(movie_tags)-1,-1,-1)]
with open("movies.txt","a",encoding="utf-8") as file:
     file.writelines(movie_names)