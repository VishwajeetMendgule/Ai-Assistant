import requests
from bs4 import BeautifulSoup
import webbrowser as wb 
import json
from googlesearch import search

import os
# a = "Open youtube"
# def openAS():
#     sites = []
#     with open(r"Apps&Sites.txt", "r") as f: #Raw String
#          for line in f:
#             name, url = line.strip().split(" = ")
#             sites.append([name.lower(), url])
#     return sites             
# AppsSites = openAS()
# # print(AppsSites)
# # print(apps,sites)                  
# for value , url in AppsSites:  
#     print(value)
         
# # print(AppsSites)
# os.system("start ms-clock:Alarm")

# key = '2adaea05489a4d4190845215251403'
# city = 'solapur'
# url = f'http://api.weatherapi.com/v1/current.json?key={key}&q={city}'
# r = requests.get(url).json()
# print(r["current"]["temp_c"])
# print(r["current"]["condition"]["text"])
# 'text': 'Sunny'
# Give notification of the temp and say Sunny or cold
def GoogleSearch(query):
    results = list(search(query, advanced=True, num_results=5)) 
    Answer = f"The search results for '{query}' are:\n[start]\n"
    for i in results:
        Answer += f"Title: {i.title}\nDescription: {i.description}\n\n"
    Answer += "[end]"
    return Answer
def Modify(Ans):
    lines = Ans.split('/n')
    non_empty = [line for line in lines if line.strip()]
    modified = '/n'.join(non_empty)
    return modified

print(Modify(GoogleSearch("Elon musk")))