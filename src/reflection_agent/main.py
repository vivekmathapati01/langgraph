from typing import List, TypedDict
from dotenv import load_dotenv
load_dotenv()

from langchain_core.messages import BaseMessage, HumanMessage
from langgraph.graph import END, StateGraph

from chains import generate_chain, reflect_chain

# Define the state structure for the graph
class GraphState(TypedDict):
    messages: List[BaseMessage]

REFLECT = "reflect"
GENERATE = "generate"

def generation_node(state: GraphState) -> GraphState:
    """Node that generates Twitter posts using the generation chain."""
    print(f"\n🔄 GENERATE - Iteration {len(state['messages'])//2 + 1}")
    result = generate_chain.invoke(state["messages"])
    print(f"✅ Generated: {result.content}")
    return {"messages": state["messages"] + [result]}

def reflection_node(state: GraphState) -> GraphState:
    """Node that provides critique and feedback using the reflection chain."""
    print(f"\n🔍 REFLECT - Analyzing tweet")
    res = reflect_chain.invoke(state["messages"])
    print(f"💭 Feedback: {res.content[:100]}...")
    return {"messages": state["messages"] + [HumanMessage(content=res.content)]}

def should_continue(state: GraphState) -> str:
    """Conditional function to decide whether to reflect or finish the conversation."""
    if len(state["messages"]) > 6:
        return END
    return REFLECT

# Initialize the graph using StateGraph (replaces deprecated MessageGraph)
builder = StateGraph(GraphState)
builder.add_node(GENERATE, generation_node)
builder.add_node(REFLECT, reflection_node)
builder.set_entry_point(GENERATE)

builder.add_conditional_edges(GENERATE, should_continue, {END: END, REFLECT: REFLECT})
builder.add_edge(REFLECT, GENERATE)

graph = builder.compile()

# Print the graph structure (Mermaid only - ASCII requires grandalf package)
print("Graph Structure:")
graph.get_graph().print_ascii()

if __name__ == "__main__":
    print("🚀 Starting Reflection Agent")
    inputs = {"messages": [HumanMessage(content="""Make this tweet better:
                                    @LangChainAI
            — newly Tool Calling feature is seriously underrated.

            After a long wait, it's  here- making the implementation of agents across different models with function calling - super easy.

            Made a video covering their newest blog post
                                  """)]}

    response = graph.invoke(inputs)

    print(f"\n🎉 COMPLETED - {len(response['messages'])} total messages")
    final_tweet = [msg for msg in response['messages'] if type(msg).__name__ == 'AIMessage'][-1]
    print(f"🏆 FINAL TWEET: {final_tweet.content}")