import httpx
import asyncio
import requests
import time
from typing import List, Tuple
from lxml import etree as ET

from src.schemas.paper import PaperInfo


async def fetch_arxiv(client, query: str) -> List[PaperInfo]:
    
    papers = []
    response = await client.get(f'https://export.arxiv.org/api/query?search_query={query}')
    try:
        root = ET.fromstring(response.content)

        for elem in root.iter():
            elem.tag = ET.QName(elem).localname

        for entry in root.findall('entry'):
            title = entry.find('title').text
            summary = entry.find('summary').text
            papers.append(
                PaperInfo(
                    title=title,
                    summary=summary
                )
            )
    except Exception as e:
        print(e)
        return papers
    
    return papers

async def fetch_papers(queries: List[str]) -> Tuple[List[PaperInfo], float]:

    initial_time = time.time()
    async with httpx.AsyncClient() as client:
        papers_lists = await asyncio.gather(*[fetch_arxiv(client, query) for query in queries])
    
    results = []
    for paper_list in papers_lists:
        results.extend(paper_list)
    final_time = time.time()
    return results, final_time - initial_time


def sync_fetch_arxiv(query):
    papers = {}
    response = requests.get(f'https://export.arxiv.org/api/query?search_query={query}')
    try:
        root = ET.fromstring(response.content)

        for elem in root.iter():
            elem.tag = ET.QName(elem).localname

        for entry in root.findall('entry'):
            title = entry.find('title').text
            summary = entry.find('summary').text
            papers[title] = summary
    except Exception as e:
        print(e)
    
    return papers
    
def sync_fetch_papers(queries: List[str]):
    
    initial_time = time.time()
    results = [sync_fetch_arxiv(query) for query in queries]
    final_time = time.time()
        
    return results, final_time - initial_time
    

if __name__ == '__main__':
    queries = ['artificial%intelligence', 'machine%learning', 'deep%learning', 'natural language processing',
    'computer vision',
    'reinforcement learning',
    'generative adversarial networks',]
    _, async_interval = asyncio.run(fetch_papers(queries))
    _, sync_interval = sync_fetch_papers(queries)
    print(f'Sync: {sync_interval} ----- Async: {async_interval}')