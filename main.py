# app/main.py

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

# Import the agent executor from your agents directory
from agents.master_agent import master_agent_executor

# Import your data loader and functions from the previous version
from app.data_loader import get_customer_by_id

# --- Pydantic Models for API Data Validation ---
class ChatRequest(BaseModel):
    """Request model for the chat endpoint."""
    message: str
    session_id: str = "default" # Placeholder for future session management

class ChatResponse(BaseModel):
    """Response model for the chat endpoint."""
    reply: str


# --- FastAPI App Initialization ---
app = FastAPI(
    title="NBFC Loan Agent API",
    description="Provides a conversational interface for the loan application process."
)


# --- API Endpoints ---
@app.post("/chat", response_model=ChatResponse)
async def chat_with_agent(request: ChatRequest):
    """
    Receives a user message and returns the Master Agent's response.
    """
    print(f"Received message: {request.message}")
    try:
        # Run the agent with the user's message
        # We pass an empty chat_history for now
        response = await master_agent_executor.ainvoke({
            "input": request.message,
            "chat_history": ""
        })
        
        # Extract the plain text output from the agent's response
        agent_reply = response.get("output", "Sorry, I encountered an error.")
        return ChatResponse(reply=agent_reply)
    
    except Exception as e:
        print(f"Error during agent execution: {e}")
        raise HTTPException(status_code=500, detail="An internal error occurred with the AI agent.")


# --- Mock Service Endpoints (from previous step) ---
@app.get("/getUserDetails/{customer_id}")
def get_user_details(customer_id: int):
    """Mock CRM Endpoint."""
    customer = get_customer_by_id(customer_id)
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")
    return {
        "name": customer["name"],
        "phone": customer["phone"],
        "pre_approved_limit": customer["pre_approved_limit"]
    }

@app.get("/getCreditScore/{customer_id}")
def get_credit_score(customer_id: int):
    """Mock Credit Bureau Endpoint."""
    customer = get_customer_by_id(customer_id)
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")
    return {"credit_score": customer["credit_score"]}