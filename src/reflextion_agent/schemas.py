from typing import List

from pydantic import BaseModel, Field
# Removed circular import - reflect_chain not needed in schemas

class Reflection(BaseModel):
    missing: str = Field(description="Critique of what is missing")
    superfluous: str = Field(description="Critique of what is superfluous")

class AnswerQuestion(BaseModel):
    answer: str = Field(description="~250 words detailed Answer the question in the language of the question")
    reflect: Reflection = Field(description="Reflect on the answer and provide a critique of the answer")
    search_queries: List[str] = Field(description="Search queries to research information and improve your answer")

class ReviseAnswer(BaseModel):
    reference: List[str] = Field(description="Reference to the answer")
    