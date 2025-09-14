"""
Banking SMS Reflection Agent Graph

This module implements the LangGraph workflow for the banking SMS reflection agent.
The graph orchestrates the generation and reflection cycles with a maximum of 6 iterations.
"""

from typing import List, Sequence, TypedDict, Annotated
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage
from langgraph.graph import END, StateGraph

from chains import generate_chain, reflect_chain
from schemas import SMSContent, ReflectionFeedback, IterationState


MAX_ITERATIONS = 2


# Define state schema for the graph
class State(TypedDict):
    messages: Annotated[Sequence[BaseMessage], "Conversation history"]
    iteration_count: int
    current_sms: SMSContent
    reflection_feedback: ReflectionFeedback
    is_final: bool


# Initialize StateGraph with the schema
builder = StateGraph(State)


def generation_node(state: State) -> State:
    """
    Generation node that creates initial or revised SMS content based on user input and feedback.
    """
    # Prepare messages for the generation chain
    generation_messages = []
    
    # Add the original user input
    if state["messages"]:
        generation_messages.append(state["messages"][0])
    
    # Add feedback from previous reflection if available
    if state.get("reflection_feedback"):
        feedback_msg = f"""
        Previous feedback:
        - Clarity Score: {state['reflection_feedback'].clarity_score}/10
        - Persuasiveness Score: {state['reflection_feedback'].persuasiveness_score}/10
        - Compliance Score: {state['reflection_feedback'].compliance_score}/10
        - Length Score: {state['reflection_feedback'].length_score}/10
        
        Strengths: {', '.join(state['reflection_feedback'].strengths)}
        Improvements needed: {', '.join(state['reflection_feedback'].improvements)}
        Missing elements: {', '.join(state['reflection_feedback'].missing_elements)}
        Compliance concerns: {', '.join(state['reflection_feedback'].compliance_concerns)}
        
        Overall feedback: {state['reflection_feedback'].overall_feedback}
        
        Please create a revised SMS content incorporating this feedback.
        """
        generation_messages.append(HumanMessage(content=feedback_msg))
    
    # Generate SMS content
    try:
        sms_content = generate_chain.invoke({"messages": generation_messages})
        
        # Create response message
        response_content = f"""
        Generated SMS Content (Iteration {state['iteration_count'] + 1}):
        
        Content: {sms_content.content}
        Tone: {sms_content.tone}
        Call to Action: {sms_content.call_to_action}
        Compliance Notes: {sms_content.compliance_notes}
        
        Character count: {len(sms_content.content)}
        """
        
        response_message = AIMessage(content=response_content)
        
        return {
            "messages": state["messages"] + [response_message],
            "iteration_count": state["iteration_count"] + 1,
            "current_sms": sms_content,
            "reflection_feedback": state.get("reflection_feedback"),
            "is_final": False
        }
        
    except Exception as e:
        error_message = AIMessage(content=f"Error generating SMS content: {str(e)}")
        return {
            "messages": state["messages"] + [error_message],
            "iteration_count": state["iteration_count"],
            "current_sms": state.get("current_sms"),
            "reflection_feedback": state.get("reflection_feedback"),
            "is_final": True
        }


def reflection_node(state: State) -> State:
    """
    Reflection node that critiques the generated SMS content and provides feedback.
    """
    if not state.get("current_sms"):
        error_message = AIMessage(content="No SMS content available for reflection")
        return {
            "messages": state["messages"] + [error_message],
            "iteration_count": state["iteration_count"],
            "current_sms": state.get("current_sms"),
            "reflection_feedback": state.get("reflection_feedback"),
            "is_final": True
        }
    
    # Prepare messages for reflection
    reflection_messages = [
        HumanMessage(content=f"""
        Please evaluate this banking SMS content:
        
        Content: {state['current_sms'].content}
        Tone: {state['current_sms'].tone}
        Call to Action: {state['current_sms'].call_to_action}
        Compliance Notes: {state['current_sms'].compliance_notes}
        Character Count: {len(state['current_sms'].content)}
        
        Provide detailed feedback on clarity, persuasiveness, compliance, and length.
        """)
    ]
    
    try:
        feedback = reflect_chain.invoke({"messages": reflection_messages})
        
        # Create response message
        response_content = f"""
        Reflection Feedback (Iteration {state['iteration_count']}):
        
        Scores:
        - Clarity: {feedback.clarity_score}/10
        - Persuasiveness: {feedback.persuasiveness_score}/10
        - Compliance: {feedback.compliance_score}/10
        - Length: {feedback.length_score}/10
        
        Strengths: {', '.join(feedback.strengths)}
        Improvements: {', '.join(feedback.improvements)}
        Missing Elements: {', '.join(feedback.missing_elements)}
        Compliance Concerns: {', '.join(feedback.compliance_concerns)}
        
        Overall Feedback: {feedback.overall_feedback}
        """
        
        response_message = AIMessage(content=response_content)
        
        return {
            "messages": state["messages"] + [response_message],
            "iteration_count": state["iteration_count"],
            "current_sms": state["current_sms"],
            "reflection_feedback": feedback,
            "is_final": False
        }
        
    except Exception as e:
        error_message = AIMessage(content=f"Error in reflection: {str(e)}")
        return {
            "messages": state["messages"] + [error_message],
            "iteration_count": state["iteration_count"],
            "current_sms": state["current_sms"],
            "reflection_feedback": state.get("reflection_feedback"),
            "is_final": True
        }


def should_continue(state: State) -> str:
    """
    Conditional edge logic to determine whether to continue iterating or end.
    """
    # End if we've reached maximum iterations
    if state["iteration_count"] >= MAX_ITERATIONS:
        return "end"
    
    # End if there's an error (is_final is True)
    if state.get("is_final", False):
        return "end"
    
    # Continue to generation for next iteration if we have SMS content
    if state.get("current_sms"):
        return "generate"
    
    # Default to end
    return "end"


# Register nodes
builder.add_node("generate", generation_node)
builder.add_node("reflect", reflection_node)

# Add edges
builder.add_edge("generate", "reflect")

# Add conditional edge from reflection
builder.add_conditional_edges(
    "reflect",
    should_continue,
    {
        "generate": "generate",  # Continue to next generation with feedback
        "end": END
    }
)

# Set entry point
builder.set_entry_point("generate")

# Compile the graph
graph = builder.compile()
def run_banking_sms_agent(user_input: str) -> dict:
    """
    Run the banking SMS reflection agent with the given user input.
    
    Args:
        user_input: The initial banking SMS content request
        
    Returns:
        Dictionary containing the final state and results
    """
    initial_state = {
        "messages": [HumanMessage(content=user_input)],
        "iteration_count": 0,
        "current_sms": None,
        "reflection_feedback": None,
        "is_final": False
    }
    
    result = graph.invoke(initial_state)
    return result
