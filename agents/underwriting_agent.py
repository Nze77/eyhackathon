# agents/underwriting_agent.py

import requests
from langchain.tools import tool

API_BASE_URL = "http://127.0.0.1:8000"

@tool
def evaluate_loan_application(customer_id: int, loan_amount: int, pre_approved_limit: int) -> str:
    """
    Evaluates a loan application based on the customer's credit score and the requested loan amount
    against their pre-approved limit. You must call the 'verify_customer_details' tool first
    to get the 'pre_approved_limit' before using this tool.
    """
    print(f"--- Calling Underwriting Agent for customer_id: {customer_id} ---")
    # Step 1: Fetch credit score from the mock API
    try:
        response = requests.get(f"{API_BASE_URL}/getCreditScore/{customer_id}")
        if response.status_code != 200:
            return "Underwriting failed. Could not fetch credit score."
        credit_score = response.json()["credit_score"]
    except requests.exceptions.RequestException as e:
        return f"Could not connect to the credit bureau service. Error: {e}"

    # Step 2: Apply underwriting business logic
    if credit_score < 700:
        return f"Loan application REJECTED. The credit score of {credit_score} is below the minimum requirement of 700."
    
    if loan_amount <= pre_approved_limit:
        return f"Loan application APPROVED. The amount {loan_amount} is within the pre-approved limit."
        
    if loan_amount <= (2 * pre_approved_limit):
        return f"Loan application PENDING. The amount {loan_amount} is above the pre-approved limit. Customer must upload a recent salary slip for further processing."
        
    if loan_amount > (2 * pre_approved_limit):
        return f"Loan application REJECTED. The amount {loan_amount} is more than double the pre-approved limit of {pre_approved_limit}."
        
    return "An unexpected error occurred in the underwriting logic."