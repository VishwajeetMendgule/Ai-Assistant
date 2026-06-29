from groq import Groq
from json import load , dump
# from googlesearch import search
import os
from dotenv import find_dotenv, load_dotenv

load_dotenv(find_dotenv())

client = Groq(os.getenv("api_key"))

System = """ Your name is Shanti and you are AI model.
 Reply only in English do not talk too much, just answer the question.
   Do not give notes in output, give only answer and do not mention traning data.
   Do not give long answers for questions like weather, news and some realtime data 
 """
Systemchat = [
    {"role": "system","content":System},
]

def aichat(query):
    # with open("log.json",'r') as f:
    #          message = load(f)
    message = []
    message.append({"role" : "user" , "content":f"{query}"})
    try: 
         completion = client.chat.completions.create(
         messages= Systemchat + message ,
         model="llama-3.3-70b-versatile",
         max_tokens=1024,
         temperature=0.7,
         top_p=1,
         stream=True,
         stop=None
         )
         reply = ""
         for chunk in completion:
             if chunk.choices[0].delta.content:
                 reply += chunk.choices[0].delta.content
         reply = reply.replace("</s>","")  

        #  message.append({"role" : "assistant" , "content":reply})       
         Systemchat.pop()
        #  with open("log.json",'w') as f:
        #      dump(message, f, indent=4)    
         return reply.strip()

    except Exception as e:
        return e    
# with open(r"E:\AI Hackathon\Prompt.txt","r") as f:
#      query = f.read()    
print(f"The Estimate time to complete the Given task would be {aichat('Hi')}")    