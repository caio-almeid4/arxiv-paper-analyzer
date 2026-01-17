from pydantic import BaseModel, Field


class PaperInfo(BaseModel):
    title: str
    summary: str
    
class PaperReview(BaseModel):
    title: str
    reason: str = Field(description='Short explaining about why this article the article is interesting')
    should_read: bool = Field(description='True if the user should read the article, else False')