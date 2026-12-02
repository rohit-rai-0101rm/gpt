from agent import get_agent

from database import init_db
from langchain_core.messages import (
    HumanMessage,
    AIMessage,
    AIMessageChunk,
    ToolMessage
)
from tools import set_current_thread_id
init_db()

agent=get_agent("gemini-2.5-flash")

thread_id = "test_thread_id"

set_current_thread_id(thread_id)

config={
    "configurable":{
        "thread_id":"test_thread_id"
    }
}


for message_chunk,metadata in agent.stream(
    {'messages':[HumanMessage(content="What is my name")]},


    config=config,
    stream_mode='messages'
):
    if message_chunk.content:
        print(message_chunk.content,end="",flush=True)