from typing import List

from pydantic import BaseModel, Field

    
class AnalyzerReview(BaseModel):
    reason: str = Field(description='Short explaining about why this article the article is interesting')
    should_read: bool = Field(description='True if the user should read the article, else False')
    

class AnalyzerKeywords(BaseModel):
    similar_keywords: List[str] = Field(description='List of similar keywords to the soecified keyword.', min_length=1, max_length=3)