from langchain.tools import tool
import requests
from tavily import TavilyClient
import os
from rich import print
from dotenv import load_dotenv
load_dotenv()

tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

@tool
def web_search(Query:str)->str:
    """Search the web for recent and reliable information on a topic.Returns Titles,URLs and snippet"""
    result = tavily.search(query=Query,max_results=3)

    out = []

    for r in result['results']:
        out.append(
            f'Title: {r['title']}\nURL:{r['url']}\nSnippet:{r['content'][:300]}\n'
        )

    return "\n-------\n".join(out)

#for 2nd tool
from bs4 import BeautifulSoup

@tool
def scrape_url(url:str)->str:
    """Scrape and return the content from ddep site of given url"""
    try:
        resp = requests.get(url,timeout=8,headers={"User-Agent":"Mozilla/5.0"})
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text,'html.parser')
        for tag in soup(["script","style","nav","footer","header"]):
            tag.decompose()
        return soup.get_text(separator=" ",strip=True)[:300]
    except Exception as e:
        return f"Could not scrape URL:{str(e)}"
