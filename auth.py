from langgraph.graph import StateGraph, END
from typing import Optional, TypedDict

class auth_state(TypedDict):
    is_authenticated: bool
    username: Optional[str]
    pwd: Optional[str]
    output: Optional[str]

auth_state_1: auth_state = {
    "username": "alice123",
    "pwd": "123",
    "is_authenticated": True,
    "output": "Login successful."
}


def input_node(state):
    if state.get('username', "") == "":
        state['username'] = input("What is your username? ")
    pwd = input("Enter your password: ")
    return {"pwd": pwd}

def validate_credentials_node(state):
    is_authenticated = (state['username'] == "alice123" and state['pwd'] == "123")
    return {"is_authenticated": is_authenticated}

def success_node(state):
    state['output'] = "Login successful."
    return state

def failure_node(state):
    state['output'] = "Login failed. Invalid username or password."
    return state

def router_node(state):
    if state['is_authenticated']:
        return "success_node"
    else:
        return "failure_node"

workflow = StateGraph(auth_state)
workflow.add_node("input", input_node)
workflow.add_node("validate_credentials", validate_credentials_node)
workflow.add_node("success", success_node)
workflow.add_node("failure", failure_node)

workflow.add_edge("input", "validate_credentials")
workflow.add_edge("success", END)
workflow.add_edge("failure", END)
workflow.add_conditional_edges(
    "validate_credentials",
    router_node,
    {"success_node": "success", "failure_node": "failure"}
)
workflow.set_entry_point("input")

app = workflow.compile()

input_state = {
    "username": "alice123",
    "pwd": "123",
    "is_authenticated": False,
    "output": None
}

final_state = app.invoke(input_state)
print(f"Final state: {final_state}")