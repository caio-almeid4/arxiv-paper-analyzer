import asyncio
import argparse

from src.fetch_papers import fetch_papers
from dotenv import load_dotenv
from loguru import logger

from src.models.llm_analyzer import Analyzer

async def main(query: str, preferences: str):
    
    load_dotenv()
    analyzer = Analyzer()
    similar_queries = await analyzer.get_similar_keywords(query)
    articles, _ = await fetch_papers(similar_queries)
    logger.info(f'{len(articles)} papers will be analyzed.')
    analysis = await asyncio.gather(*[analyzer.analyze_paper(article, preferences) for article in articles])
    
    for a in analysis:
        if a.should_read:
            logger.info(f'{a.title}:{a.reason}')
            
    return analysis


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        prog='Arxiv Articles Analyzer', 
        description='Analyze Arxiv Articles for a specified keyword using LLM')
    
    parser.add_argument('keyword', nargs='+', type=str)
    parser.add_argument('-p', '--preferences', type=str, default='')
    args = parser.parse_args()
    query = ' '.join(args.keyword)
    asyncio.run(main(query=query, preferences=args.preferences))

