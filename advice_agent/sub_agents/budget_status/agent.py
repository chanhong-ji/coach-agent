from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm
from constants import MODEL_OPENAI_GPT_4_1_MINI
from .prompt import PROMPT, DESCRIPTION
from ....models import InputData

model = LiteLlm(model=MODEL_OPENAI_GPT_4_1_MINI)

budget_status_agent = Agent(
    model=model,
    name="BudgetStatusAgent",
    description=DESCRIPTION,
    instruction=PROMPT,
    input_schema=InputData,
    output_key="budget_status_output",
)
