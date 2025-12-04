from pydantic import BaseModel, Field
from typing import Optional, Literal


class Budget(BaseModel):
    categoryName: str = Field(..., description="The name of the category")
    totalExpense: float = Field(
        ...,
        description="The total expense for the category which user spent in the category",
    )
    budget: float = Field(..., description="The budget for the category")


class MonthlyExpenseTotal(BaseModel):
    month: int = Field(..., description="The month of the expense in number")
    totalExpense: float = Field(
        ..., description="The total expense for the month which user spent in the month"
    )


class Expense(BaseModel):
    name: str = Field(..., description="The name of the expense")
    amount: float = Field(..., description="The amount of the expense")
    postedAt: str = Field(
        ..., description="ISO 8601 datetime string, e.g. 2025-11-28T15:00:00Z"
    )
    accountName: Optional[str] = Field(
        default=None, description="The name of the payment method (optional)"
    )
    categoryName: Optional[str] = Field(
        default=None, description="The name of the category of the expense (optional)"
    )


class InputData(BaseModel):
    thisMonthTotalExpense: float = Field(
        ..., description="The total expense for the month"
    )
    thisMonthBudgets: list[Budget] = Field(..., description="The budgets for the month")
    monthlyExpenseTotals: list[MonthlyExpenseTotal] = Field(
        ..., description="The total expenses for each month"
    )
    thisMonthExpenses: list[Expense] = Field(
        ..., description="The expenses for the month"
    )


AdviceType = Literal[
    "SUMMARY_REPORT", "HABIT_INSIGHT", "BUDGET_STATUS", "CATEGORY_TIPS"
]


AdviceTag = Literal["ON_TRACK", "WATCH", "WARNING", "OVERRUN"]


class AdviceOutputSchema(BaseModel):
    type: AdviceType = Field(..., description="The type of advice")
    adviceText: str = Field(..., description="The advice text in Korean")
    tag: Optional[AdviceTag] = Field(
        default=None, description="The category status (optional)"
    )
    categoryName: Optional[str] = Field(
        default=None, description="The category name (optional)"
    )


class AdviceListOutputSchema(BaseModel):
    advices: list[AdviceOutputSchema] = Field(..., description="List of advice outputs")
