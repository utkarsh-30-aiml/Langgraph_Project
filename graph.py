from typing import TypedDict

from langgraph.graph import (
    StateGraph,
    END
)

from langgraph.prebuilt import create_react_agent

from langchain_core.messages import (
    HumanMessage,
    AIMessage
)

from database import load_messages

from llm import llm
from tools import TOOLS


agent = create_react_agent(
    model=llm,
    tools=TOOLS
)


class ChatState(TypedDict):

    thread_id: str
    message: str
    response: str


def chatbot(state):

    db_messages = load_messages(
        state["thread_id"]
    )

    history = []

    for role, content in db_messages:

        if role == "user":

            history.append(
                HumanMessage(
                    content=content
                )
            )

        else:

            history.append(
                AIMessage(
                    content=content
                )
            )

    history.append(
        HumanMessage(
            content=state["message"]
        )
    )

    result = agent.invoke(
        {
            "messages": history
        }
    )

    response = result[
        "messages"
    ][-1].content

    return {
        "response": response
    }


builder = StateGraph(ChatState)

builder.add_node(
    "chatbot",
    chatbot
)

builder.set_entry_point(
    "chatbot"
)

builder.add_edge(
    "chatbot",
    END
)

graph = builder.compile()