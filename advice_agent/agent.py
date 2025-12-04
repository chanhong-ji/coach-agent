from google.adk.agents import Agent
from .models import AdviceListOutputSchema, InputData
from google.adk.tools.agent_tool import AgentTool
from google.adk.models.lite_llm import LiteLlm
from google.adk.tools.tool_context import ToolContext
from .sub_agents.habit_insight.agent import habit_insight_agent
from .prompt import PROMPT
from constants import MODEL_OPENAI_GPT_4_1_MINI
from .sub_agents.monthly_summary.agent import monthly_summary_agent
from .sub_agents.category_advisor_loop.agent import category_advisor_loop_agent

model = LiteLlm(model=MODEL_OPENAI_GPT_4_1_MINI)


def make_result(tool_context: ToolContext) -> AdviceListOutputSchema:
    state = tool_context.state
    monthly_summary_output = state.get("monthly_summary_output")
    habit_insight_output = state.get("habit_insight_output")
    # budget_status_output = state.get("budget_status_output")
    category_advisor_output = state.get("category_advisor_output")

    result = []
    if monthly_summary_output:
        if isinstance(monthly_summary_output, list):
            result.extend(monthly_summary_output)
        else:
            result.append(monthly_summary_output)

    if habit_insight_output:
        if isinstance(habit_insight_output, list):
            result.extend(habit_insight_output)
        else:
            result.append(habit_insight_output)

    # if budget_status_output:
    #     if isinstance(budget_status_output, list):
    #         result.extend(budget_status_output)
    #     else:
    #         result.append(budget_status_output)

    if category_advisor_output:
        if isinstance(category_advisor_output, list):
            result.extend(category_advisor_output)
        else:
            result.append(category_advisor_output)

    return {"advices": result}


advice_agent = Agent(
    tools=[
        AgentTool(agent=monthly_summary_agent),
        AgentTool(agent=habit_insight_agent),
        AgentTool(agent=category_advisor_loop_agent),
        make_result,
    ],
    name="ExpenseAnalyzerCoordinator",
    instruction=PROMPT,
    input_schema=InputData,
    output_schema=AdviceListOutputSchema,
    model=model,
)
