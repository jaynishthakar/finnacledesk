"""Module 3b: the agent. The AI model decides which tool to call; the desk calls it; the model answers.

Use the helpers in model_tools.py: list_tools(), call_model(), call_tool(), tool_reply(),
ai_step() and tool_step().
"""

from time import perf_counter
from typing import TypedDict

from google.genai import types
from langgraph.graph import END, START, StateGraph
from mcp import ClientSession

import model_tools

MAX_AI_CALLS = 4  # a confused model must not loop and spend money


class AgentState(TypedDict):
    messages: list[types.Content]
    pending_calls: list[types.FunctionCall]
    reply: str
    steps: list[dict]
    ai_calls: int
    input_tokens: int
    output_tokens: int
    total_tokens: int
    tool_results: list[dict]


async def answer(session: ClientSession, text: str, asker_id: str) -> dict:
    """Answer one message with a LangGraph StateGraph: a model step, a tool step, and a routing edge.

    Start the conversation with the employee's message:
        [types.Content(role="user", parts=[types.Part(text=text)])]
    After the model step, the edge goes to the tool step if the model asked for tools (and fewer
    than MAX_AI_CALLS calls have been made), otherwise it ends. After the tool step, go back to the
    model. Change state only inside the steps; LangGraph ignores state changed in an edge.

    Return a dict with:
    - reply: the model's final text ("" if it stopped at the limit without one);
    - steps: the "What I did" lines in the order they happened (use ai_step() and tool_step());
    - ai_calls, input_tokens, output_tokens, total_tokens: summed over the AI calls;
    - tool_results: a list of {"name": tool name, "data": what the tool returned}.
    """
    tools = await model_tools.list_tools(session)

    async def run_model(state: AgentState) -> dict:
        result = await model_tools.call_model(state["messages"], tools)
        calls = result["tool_calls"]
        ai_calls = state["ai_calls"] + 1
        usage = result["usage_metadata"]
        return {
            "messages": state["messages"] + [result["content"]],
            "pending_calls": calls,
            "reply": "" if calls else result["text"],
            "steps": state["steps"] + [model_tools.ai_step(ai_calls, result)],
            "ai_calls": ai_calls,
            "input_tokens": state["input_tokens"] + usage["input_tokens"],
            "output_tokens": state["output_tokens"] + usage["output_tokens"],
            "total_tokens": state["total_tokens"] + usage["total_tokens"],
        }

    async def run_tools(state: AgentState) -> dict:
        calls_and_results = []
        steps = []
        tool_results = []
        for call in state["pending_calls"]:
            start = perf_counter()
            try:
                result = await model_tools.call_tool(session, call.name, call.args or {}, asker_id)
            except Exception as error:
                result = error
            else:
                tool_results.append({"name": call.name, "data": result})
            calls_and_results.append((call, result))
            steps.append(model_tools.tool_step(call.name, result, round(perf_counter() - start, 2)))
        return {
            "messages": state["messages"] + [model_tools.tool_reply(calls_and_results)],
            "pending_calls": [],
            "steps": state["steps"] + steps,
            "tool_results": state["tool_results"] + tool_results,
        }

    def next_step(state: AgentState) -> str:
        if state["pending_calls"] and state["ai_calls"] < MAX_AI_CALLS:
            return "tools"
        return END

    graph = StateGraph(AgentState)
    graph.add_node("model", run_model)
    graph.add_node("tools", run_tools)
    graph.add_edge(START, "model")
    graph.add_conditional_edges("model", next_step, {"tools": "tools", END: END})
    graph.add_edge("tools", "model")

    state = await graph.compile().ainvoke({
        "messages": [types.Content(role="user", parts=[types.Part(text=text)])],
        "pending_calls": [],
        "reply": "",
        "steps": [],
        "ai_calls": 0,
        "input_tokens": 0,
        "output_tokens": 0,
        "total_tokens": 0,
        "tool_results": [],
    })
    return {
        "reply": state["reply"],
        "steps": state["steps"],
        "ai_calls": state["ai_calls"],
        "input_tokens": state["input_tokens"],
        "output_tokens": state["output_tokens"],
        "total_tokens": state["total_tokens"],
        "tool_results": state["tool_results"],
    }
