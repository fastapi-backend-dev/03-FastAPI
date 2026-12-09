from fastapi import FastAPI, HTTPException, status, Path, Query
from pydantic import BaseModel, Field
from typing import Optional

app = FastAPI()


class Expense:
    id: int
    title: str
    amount: float
    category: str
    year: int

    def __init__(self, id: int, title: str, amount: float, category: str, year: int):
        self.id = id
        self.title = title
        self.amount = amount
        self.category = category
        self.year = year


class ExpenseRequest(BaseModel):
    id: Optional[int] = Field(default=None, description="ID is optional for create")
    title: str = Field(min_length=3, max_length=50)
    amount: float = Field(ge=0.0)
    category: str = Field(min_length=3, max_length=50)
    year: int = Field(ge=2000, le=2030)

    model_config = {
        "json_schema_extra": {
            "example": {
                "title": "Expense title",
                "amount": "50.45",
                "category": "Expense category",
                "year": 2025
            }
        }
    }


EXPENSES = [
    Expense(1, "Monthly Metro Card Recharge", 1200.00, "Commute", 2026),
    Expense(2, "Fiber Broadband Subscription", 999.00, "Bills", 2026),
    Expense(3, "Weekly Fresh Groceries", 845.50, "Food", 2026),
    Expense(4, "Cloud Storage & Domain Renewal", 1499.00, "Tech", 2025),
    Expense(5, "Coffee & Team Lunch", 320.00, "Food", 2026),
]


@app.get("/", status_code=status.HTTP_200_OK)
async def home():
    return {"message": "Hello, World!!"}


@app.get("/expenses", status_code=status.HTTP_200_OK)
async def get_expenses():
    return EXPENSES


@app.get("/expenses/{expense_id}", status_code=status.HTTP_200_OK)
async def get_expense(expense_id: int=Path(ge=1)):
    for expense in EXPENSES:
        if expense.id == expense_id:
            return expense
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Expense not found...")


@app.get("/expenses/categories/", status_code=status.HTTP_200_OK)
async def filter_by_category(category: str=Query(min_length=3)):
    expenses_to_return = [
        expense for expense in EXPENSES
        if expense.category == category
    ]
    return expenses_to_return


@app.get("/expenses/year/", status_code=status.HTTP_200_OK)
async def filter_by_year(year: int):
    expenses_to_return = [
        expense for expense in EXPENSES
        if expense.year == year
    ]
    return expenses_to_return


@app.post("/expenses", status_code=status.HTTP_201_CREATED)
async def create_expense(expense_req: ExpenseRequest):
    new_expense = Expense(**expense_req.model_dump())
    new_expense.id = get_id()
    EXPENSES.append(new_expense)


def get_id():
    new_id = max(expense.id for expense in EXPENSES) + 1 if EXPENSES else 1
    return new_id


@app.put("/expenses/{expense_id}", status_code=status.HTTP_204_NO_CONTENT)
async def update_expense(exp_req: ExpenseRequest, expense_id: int):
    expense_updated = False
    for i in range(len(EXPENSES)):
        if EXPENSES[i].id == expense_id:
            EXPENSES[i] = Expense(**exp_req.model_dump())
            EXPENSES[i].id = expense_id
            expense_updated = True
            break

    if not expense_updated:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Expense not found...")


@app.delete("/expenses/{expense_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_expense(expense_id: int):
    expense_deleted = False
    for i in range(len(EXPENSES)):
        if EXPENSES[i].id == expense_id:
            EXPENSES.pop(i)
            expense_deleted = True
            break

    if not expense_deleted:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Expense not found...")

