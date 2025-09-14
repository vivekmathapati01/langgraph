"""
Reflection Agent Chains

This module implements a reflection-based AI system for generating and improving Twitter posts.
The system uses two main components:
1. A generation chain that creates Twitter posts
2. A reflection chain that critiques and provides feedback on posts

This enables an iterative improvement process where posts can be refined based on AI-generated feedback.
"""

from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_openai import ChatOpenAI

# Reflection prompt template - acts as a critic/reviewer
# This prompt defines the role of a viral Twitter influencer who grades tweets
reflection_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are a viral twitter influencer grading a tweet. Generate critique and recommendations for the user's tweet."
            "Always provide detailed recommendations, including requests for length, virality, style, etc.",
        ),
        # MessagesPlaceholder allows dynamic insertion of conversation history
        # This enables the critic to see the full context of the conversation
        MessagesPlaceholder(variable_name="messages"),
    ]
)

# Generation prompt template - acts as a content creator
# This prompt defines the role of a tech influencer assistant who writes tweets
generation_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are a twitter techie influencer assistant tasked with writing excellent twitter posts."
            " Generate the best twitter post possible for the user's request."
            " If the user provides critique, respond with a revised version of your previous attempts.",
        ),
        # MessagesPlaceholder allows the generator to see previous attempts and feedback
        MessagesPlaceholder(variable_name="messages"),
    ]
)

# Initialize the language model (OpenAI GPT)
# This is the actual AI that will process the prompts
llm = ChatOpenAI()

# Create the processing chains by combining prompts with the language model
# The pipe operator (|) chains the prompt template to the LLM
# This creates executable chains that can process messages

# Generation chain: Takes user input and generates Twitter posts
generate_chain = generation_prompt | llm

# Reflection chain: Takes generated content and provides critique/feedback
reflect_chain = reflection_prompt | llm