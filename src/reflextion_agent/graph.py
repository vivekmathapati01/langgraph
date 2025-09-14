from typing import List, Sequence, TypedDict, Annotated
from langchain_core.messages import BaseMessage, ToolMessage
from langgraph.graph import END, StateGraph

from chains import revisor, first_responder
from tool_executor import execute_tools


MAX_ITERATIONS = 2

# 1. Define state schema with a `messages` key
class State(TypedDict):
    messages: Annotated[Sequence[BaseMessage], "Conversation history"]


# 2. Initialize StateGraph with the schema
builder = StateGraph(State)


# 3. Wrap your existing nodes to return a dict { "messages": ... }
def draft_node(state: State) -> State:
    result = first_responder.invoke({"messages": state["messages"]})
    return {"messages": state["messages"] + [result]}

def execute_tools_node(state: State) -> State:
    result = execute_tools.invoke(state)
    return {"messages": state["messages"] + result["messages"]}

def revise_node(state: State) -> State:
    result = revisor.invoke({"messages": state["messages"]})
    return {"messages": state["messages"] + [result]}


# 4. Register nodes
builder.add_node("draft", draft_node)
builder.add_node("execute_tools", execute_tools_node)
builder.add_node("revise", revise_node)

# 5. Connect edges
builder.add_edge("draft", "execute_tools")
builder.add_edge("execute_tools", "revise")


# 6. Conditional edge logic (same as your loop)
def event_loop(state: State) -> str:
    count_tool_visits = sum(isinstance(item, ToolMessage) for item in state["messages"])
    if count_tool_visits > MAX_ITERATIONS:
        return END
    return "execute_tools"

builder.add_conditional_edges("revise", event_loop, {END: END, "execute_tools": "execute_tools"})


# 7. Entry point
builder.set_entry_point("draft")

# 8. Compile
graph = builder.compile()


# 9. Run
res = graph.invoke(
    {"messages": ["Write about AI-Powered SOC / autonomous soc problem domain, "
                  "list startups that do that and raised capital."]}
)

# Print the last message content
print("Last message:", res["messages"][-1].content)
print("All messages:", res["messages"])
