"""
Schemas for Banking SMS Reflection Agent

This module defines the data structures used for SMS content generation and reflection.
"""

from typing import List
from pydantic import BaseModel, Field


class SMSContent(BaseModel):
    """Schema for SMS content with banking context."""
    content: str = Field(description="The SMS message content (max 160 characters)")
    tone: str = Field(description="The tone of the message (professional, friendly, urgent, etc.)")
    call_to_action: str = Field(description="The call to action in the message")
    compliance_notes: str = Field(description="Any compliance or regulatory considerations")


class ReflectionFeedback(BaseModel):
    """Schema for reflection feedback on SMS content."""
    clarity_score: int = Field(description="Clarity score from 1-10", ge=1, le=10)
    persuasiveness_score: int = Field(description="Persuasiveness score from 1-10", ge=1, le=10)
    compliance_score: int = Field(description="Compliance score from 1-10", ge=1, le=10)
    length_score: int = Field(description="Length appropriateness score from 1-10", ge=1, le=10)
    
    strengths: List[str] = Field(description="List of strengths in the current SMS")
    improvements: List[str] = Field(description="List of specific improvements needed")
    missing_elements: List[str] = Field(description="List of missing elements that should be added")
    compliance_concerns: List[str] = Field(description="List of any compliance or regulatory concerns")
    
    overall_feedback: str = Field(description="Overall feedback and recommendations for improvement")


class IterationState(BaseModel):
    """Schema for tracking iteration state."""
    iteration_count: int = Field(description="Current iteration number", ge=0, le=6)
    sms_content: SMSContent = Field(description="Current SMS content")
    reflection_feedback: ReflectionFeedback = Field(description="Latest reflection feedback")
    is_final: bool = Field(description="Whether this is the final iteration", default=False)
