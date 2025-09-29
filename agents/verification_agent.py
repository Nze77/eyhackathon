# agents/verification_agent.py

import requests
from langchain.tools import tool

API_BASE_URL = "http://127.0.0.1:8000"

@tool
def verify_customer_details(customer_id: int) -> str:
    """
    Verifies customer details by calling the CRM API.
    Returns the customer's details if found, otherwise returns an error message.
    Use this tool first to get the customer's pre-approved limit before underwriting.
    """
    print(f"--- Calling Verification Agent for customer_id: {customer_id} ---")
    try:
        response = requests.get(f"{API_BASE_URL}/getUserDetails/{customer_id}")
        
        if response.status_code == 200:
            return f"Verification successful. Customer details: {response.json()}"
        elif response.status_code == 404:
            return "Verification failed. Customer ID not found."
        else:
            return f"An error occurred during verification. Status code: {response.status_code}"
    except requests.exceptions.RequestException as e:
        return f"Could not connect to the verification service. Error: {e}"