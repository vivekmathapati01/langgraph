"""
Banking SMS Reflection Agent Chains

This module implements the generation and reflection chains for creating and improving banking SMS content.
The system uses two main components:
1. A generation chain that creates banking SMS content
2. A reflection chain that critiques and provides feedback on SMS content

This enables an iterative improvement process where SMS content can be refined based on AI-generated feedback.
"""

import os
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import PydanticOutputParser
from schemas import SMSContent, ReflectionFeedback

# Load environment variables
load_dotenv()


# Initialize the language model (OpenAI GPT)
llm = ChatOpenAI(model="gpt-4", temperature=0.7)

# Output parsers for structured responses
sms_parser = PydanticOutputParser(pydantic_object=SMSContent)
reflection_parser = PydanticOutputParser(pydantic_object=ReflectionFeedback)


# Generation prompt template - acts as a banking SMS content creator
generation_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """You are an expert banking SMS content creator with deep knowledge of financial services, 
            compliance requirements, and customer communication best practices.

            Your task is to create compelling, compliant, and effective SMS messages for banking products and services.

            Key requirements:
            - Keep messages under 160 characters
            - Use clear, professional language
            - Include appropriate call-to-action
            - Ensure compliance with banking regulations
            - Consider customer trust and security
            - Make content engaging but not misleading

            If the user provides feedback or critique, incorporate those suggestions into a revised version.

            {format_instructions}"""
        ),
        MessagesPlaceholder(variable_name="messages"),
    ]
).partial(format_instructions=sms_parser.get_format_instructions())

# Reflection prompt template - acts as a banking compliance and marketing expert
reflection_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """You are a senior banking compliance officer and marketing expert with 20+ years of experience 
            in financial services communication. Your role is to critically evaluate SMS content for banking products.

            Evaluate the SMS content on these dimensions:
            1. Clarity (1-10): Is the message clear and easy to understand?
            2. Persuasiveness (1-10): Does it effectively encourage the desired action?
            3. Compliance (1-10): Does it meet banking regulations and best practices?
            4. Length (1-10): Is the length appropriate for SMS format?

            Provide specific, actionable feedback including:
            - What works well (strengths)
            - What needs improvement
            - Missing elements that should be added
            - Any compliance or regulatory concerns
            - Overall recommendations for improvement

            Consider banking-specific factors:
            - Regulatory compliance (FDIC, CFPB guidelines)
            - Customer protection and transparency
            - Anti-fraud measures
            - Privacy considerations
            - Brand reputation and trust

            {format_instructions}"""
        ),
        MessagesPlaceholder(variable_name="messages"),
    ]
).partial(format_instructions=reflection_parser.get_format_instructions())

# Create the processing chains by combining prompts with the language model and parsers
# Generation chain: Takes user input and generates banking SMS content
generate_chain = generation_prompt | llm | sms_parser

# Reflection chain: Takes generated content and provides critique/feedback
reflect_chain = reflection_prompt | llm | reflection_parser
