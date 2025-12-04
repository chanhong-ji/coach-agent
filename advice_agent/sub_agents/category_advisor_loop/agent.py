from google.adk.agents import Agent, LoopAgent, SequentialAgent
from google.adk.models.lite_llm import LiteLlm
from pydantic import BaseModel, Field
from constants import MODEL_OPENAI_GPT_4_1_MINI
from .prompt import VALIDATOR_PROMPT, VALIDATOR_DESCRIPTION
from ..category_advisor.agent import category_advisor_agent


model = LiteLlm(model=MODEL_OPENAI_GPT_4_1_MINI)


class CategoryValidationResult(BaseModel):
    isValid: bool = Field(..., description="Whether the output passes validation")
    issues: list[str] = Field(
        default_factory=list, description="List of validation issues found"
    )
    escalate: bool = Field(
        ..., description="Whether to escalate (retry) due to validation failure"
    )


category_validator_agent = Agent(
    model=model,
    name="CategoryValidatorAgent",
    description=VALIDATOR_DESCRIPTION,
    instruction=VALIDATOR_PROMPT,
    output_schema=CategoryValidationResult,
    output_key="category_validation_result",
)

# LoopAgent: 검증 실패 시 최대 2번까지 재시도
category_advisor_loop_agent = LoopAgent(
    name="CategoryAdvisorLoopAgent",
    sub_agents=[
        category_advisor_agent,
        category_validator_agent,
    ],
    max_iterations=2,
)
