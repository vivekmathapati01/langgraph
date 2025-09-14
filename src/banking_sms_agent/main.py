"""
Banking SMS Reflection Agent - Main Entry Point

This module provides the main interface for running the banking SMS reflection agent.
It demonstrates how to use the agent with example inputs and provides a simple CLI interface.
"""

import os
from dotenv import load_dotenv
from graph import run_banking_sms_agent
from schemas import SMSContent, ReflectionFeedback

# Load environment variables
load_dotenv()


def print_results(result: dict):
    """
    Print the results of the banking SMS agent in a formatted way.
    
    Args:
        result: The result dictionary from the agent
    """
    print("\n" + "="*80)
    print("BANKING SMS REFLECTION AGENT RESULTS")
    print("="*80)
    
    # Print all messages
    print("\nCONVERSATION HISTORY:")
    print("-" * 40)
    for i, message in enumerate(result["messages"]):
        print(f"\nMessage {i+1} ({message.__class__.__name__}):")
        print(message.content)
    
    # Print final SMS content if available
    if result.get("current_sms"):
        sms = result["current_sms"]
        print(f"\nFINAL SMS CONTENT:")
        print("-" * 40)
        print(f"Content: {sms.content}")
        print(f"Character Count: {len(sms.content)}")
        print(f"Tone: {sms.tone}")
        print(f"Call to Action: {sms.call_to_action}")
        print(f"Compliance Notes: {sms.compliance_notes}")
    
    # Print final reflection feedback if available
    if result.get("reflection_feedback"):
        feedback = result["reflection_feedback"]
        print(f"\nFINAL REFLECTION FEEDBACK:")
        print("-" * 40)
        print(f"Clarity Score: {feedback.clarity_score}/10")
        print(f"Persuasiveness Score: {feedback.persuasiveness_score}/10")
        print(f"Compliance Score: {feedback.compliance_score}/10")
        print(f"Length Score: {feedback.length_score}/10")
        print(f"\nStrengths: {', '.join(feedback.strengths)}")
        print(f"Improvements: {', '.join(feedback.improvements)}")
        print(f"Missing Elements: {', '.join(feedback.missing_elements)}")
        print(f"Compliance Concerns: {', '.join(feedback.compliance_concerns)}")
        print(f"\nOverall Feedback: {feedback.overall_feedback}")
    
    print(f"\nTotal Iterations: {result['iteration_count']}")
    print("="*80)


def run_example():
    """
    Run the agent with the provided example input.
    """
    example_input = "Home loan interest rate have slashed to 6.7% apply now"
    
    print("Running Banking SMS Reflection Agent...")
    print(f"Input: {example_input}")
    
    try:
        result = run_banking_sms_agent(example_input)
        print_results(result)
    except Exception as e:
        print(f"Error running agent: {str(e)}")
        print("Make sure you have set up your OpenAI API key in the environment variables.")


def interactive_mode():
    """
    Run the agent in interactive mode where users can input their own banking SMS requests.
    """
    print("Banking SMS Reflection Agent - Interactive Mode")
    print("Enter your banking SMS content request (or 'quit' to exit):")
    
    while True:
        user_input = input("\n> ").strip()
        
        if user_input.lower() in ['quit', 'exit', 'q']:
            print("Goodbye!")
            break
        
        if not user_input:
            print("Please enter a valid input.")
            continue
        
        print(f"\nProcessing: {user_input}")
        try:
            result = run_banking_sms_agent(user_input)
            print_results(result)
        except Exception as e:
            print(f"Error running agent: {str(e)}")


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "--interactive":
        interactive_mode()
    else:
        run_example()
