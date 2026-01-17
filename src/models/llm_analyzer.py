import os
from typing import List
from openai import AsyncOpenAI

from src.schemas.analyzer import AnalyzerKeywords, AnalyzerReview
from src.schemas.paper import PaperInfo, PaperReview

class Analyzer:
    
    
    def __init__(self):
        self.client: AsyncOpenAI = self._get_client()
    
    @staticmethod   
    def _get_client():
        
        api_key=os.getenv('OPENAI_API_KEY')
        
        if not api_key:
            raise ValueError('OPENAI_API_KEY is not defined.')
        
        return AsyncOpenAI(
            api_key=api_key
        )
        
    async def get_similar_keywords(self, keyword: str) -> List[str]:
        
        similar_keywords = [keyword]
        prompt = f"""
        Your goal is to return a list with at least one and maximun three similar keywords to the
        below keyword to improve Arxiv Paper search:
        
        {keyword}
        """
        
        response = await self.client.chat.completions.parse(
            model='gpt-4o-mini',
            messages=[
                {
                    'role': 'user',
                    'content': prompt
                }
            ],
            response_format=AnalyzerKeywords,
            temperature=0.3
        )
        
        similar_keywords.extend(response.choices[0].message.parsed.similar_keywords)
        return similar_keywords

        
    async def analyze_paper(self, paper_info: PaperInfo, preferences: str) -> AnalyzerReview:
        
        prompt = f"""
        You are an expert research paper analyst. Analyze the following paper and determine if it's worth reading.

        Title: {paper_info.title}
        Abstract: {paper_info.summary}

        User preferences: {preferences}

        Evaluate based on:
        - Relevance to user's preferences
        - Novelty and impact potential
        - Practical applicability
        - Technical depth vs hype

        Provide:
        1. reason: 2-3 sentences explaining why to read or skip (be direct, no fluff)
        2. should_read: true/false

        Be critical. Most papers aren't worth reading. Only recommend if genuinely valuable.
        """
        
        response = await self.client.chat.completions.parse(
            model='gpt-4.1-mini',
            messages=[
                {
                    'role': 'user',
                    'content': prompt
                }
            ],
            response_format=AnalyzerReview,
            temperature=0.2
        )
        
        return PaperReview(
            title=paper_info.title, 
            **response.choices[0].message.parsed.model_dump())
        