#!/usr/bin/env python3
"""
Test script for the Banking SMS Reflection Agent

This script demonstrates how to use the banking SMS reflection agent
with the provided example input.
"""

import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from banking_sms_agent.main import run_example, interactive_mode

if __name__ == "__main__":
    print("Banking SMS Reflection Agent Test")
    print("=" * 50)
    
    # Check if OpenAI API key is set
    if not os.getenv("OPENAI_API_KEY"):
        print("Warning: OPENAI_API_KEY environment variable not set.")
        print("Please set your OpenAI API key to run the agent.")
        print("You can set it by running: export OPENAI_API_KEY='your-api-key'")
        print("\nThe agent structure is ready. Here's what it does:")
        print("1. Takes user input (e.g., 'Home loan interest rate have slashed to 6.7% apply now')")
        print("2. Generation node creates initial SMS content")
        print("3. Reflection node reviews and provides feedback")
        print("4. Conditional edge runs for up to 6 iterations")
        print("5. Returns refined SMS content with detailed feedback")
        sys.exit(1)
    
    # Run the example
    run_example()
