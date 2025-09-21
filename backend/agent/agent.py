# backend/agent/agent.py

from agents import Agent, Runner
from config import settings
from agent.instructions import get_instructions
from agent.tools import (
    tool_create_student,
    tool_get_student,
    tool_update_student,
    tool_delete_student,
    tool_list_students,
    tool_get_total_students,
    tool_students_by_department,
    tool_recent_students,
    tool_active_students_last_7_days,
    tool_send_email,
    search_smit_knowledge,
    # Spec-aligned wrappers
    add_student,
    get_student,
    update_student,
    delete_student,
    list_students,
    get_total_students,
    get_students_by_department,
    get_recent_onboarded_students,
    get_active_students_last_7_days,
    get_cafeteria_timings,
    get_library_hours,
    get_event_schedule,
    send_email,
)
from agent.memory import create_session
from openai.types.responses import ResponseTextDeltaEvent

def get_agent():
    instr = get_instructions()
    tools = [
        tool_create_student,
        tool_get_student,
        tool_update_student,
        tool_delete_student,
        tool_list_students,
        tool_get_total_students,
        tool_students_by_department,
        tool_recent_students,
        tool_active_students_last_7_days,
        tool_send_email,
        search_smit_knowledge,
        # Spec-aligned wrappers
        add_student,
        get_student,
        update_student,
        delete_student,
        list_students,
        get_total_students,
        get_students_by_department,
        get_recent_onboarded_students,
        get_active_students_last_7_days,
        get_cafeteria_timings,
        get_library_hours,
        get_event_schedule,
        send_email,
    ]
    agent = Agent(
        name="CampusAdminAgent",
        instructions=instr,
        tools=tools,
    )
    return agent

def run_agent_sync(user_id: str, message: str) -> str:
    agent = get_agent()
    session = create_session(user_id)  # 👈 session now passed into Runner
    result = Runner.run_sync(agent, message, session=session)
    return result.final_output

async def run_agent_async(user_id: str, message: str) -> str:
    agent = get_agent()
    session = create_session(user_id)
    result = await Runner.run(agent, message, session=session)
    return result.final_output

def stream_agent(user_id: str, message: str):
    agent = get_agent()
    session = create_session(user_id)  # 👈 session now passed into Runner
    return Runner.run_streamed(agent, message, session=session)

async def stream_agent_async(user_id: str, message: str):
    agent = get_agent()
    session = create_session(user_id)
    result = Runner.run_streamed(agent, message, session=session)
    async for event in result.stream_events():
        if event.type == "raw_response_event" and isinstance(event.data, ResponseTextDeltaEvent):
            yield event.data.delta
