from google.adk.runners import Runner
from advice_agent.agent import advice_agent
from advice_agent.models import AdviceListOutputSchema
from google.adk.sessions import DatabaseSessionService
from google.genai.types import Content, Part
import json


db_url = "sqlite:///./advice_agent.db"
session_service = DatabaseSessionService(db_url=db_url)


runner = Runner(
    agent=advice_agent,
    app_name="advice_agent",
    session_service=session_service,
)


async def run_advice_agent(input_data: dict) -> AdviceListOutputSchema:
    # Filter out invalid expenses (missing required fields)
    if "thisMonthExpenses" in input_data:
        valid_expenses = []
        for expense in input_data["thisMonthExpenses"]:
            # Check if expense has all required fields: name, amount, postedAt
            if (
                isinstance(expense, dict)
                and "name" in expense
                and "amount" in expense
                and "postedAt" in expense
            ):
                valid_expenses.append(expense)
        input_data["thisMonthExpenses"] = valid_expenses

    user_id = "demo_user"
    session = await session_service.create_session(
        app_name="advice_agent",
        user_id=user_id,
    )

    content = Content(role="user", parts=[Part(text=json.dumps(input_data))])
    async for event in runner.run_async(
        new_message=content,
        session_id=session.id,
        user_id=user_id,
    ):
        if event.is_final_response():
            result = event.content.parts[0].text

    return result
