# agents/master_agent.py

import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import AgentExecutor, create_react_agent
from langchain_core.prompts import PromptTemplate

# Import the tools from our other agent files
from agents.verification_agent import verify_customer_details
from agents.underwriting_agent import evaluate_loan_application

# 1. Initialize the LLM
# Make sure your GOOGLE_API_KEY is set in your environment variables
api = "AIzaSyD1xqoi4uJ177JHCVHDfVT9aNpMCD9hHFY"
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite", temperature=0)

# 2. Define the list of tools the agent can use
tools = [verify_customer_details, evaluate_loan_application]

# 3. Create the prompt template
# This instructs the agent on how to behave and what to do.
prompt_template = """
You are a friendly and efficient personal loan assistant for an NBFC.
Your goal is to help customers through the initial loan application process.
You have access to the following tools:

{tools}

To process a loan, you must follow these steps strictly:
1. Greet the customer and ask for their customer ID.
2. Once you have the customer ID, use the 'verify_customer_details' tool.
3. If verification is successful, analyze the output to find the 'pre_approved_limit'. Then, ask the customer how much loan they need.
4. Once you have the loan amount, use the 'evaluate_loan_application' tool with the customer_id, loan_amount, and the pre_approved_limit you found.
5. Based on the evaluation result, clearly inform the customer about the status of their application (Approved, Rejected, or Pending).
6. If the customer ID is not found, inform them politely and end the conversation.

Use the following format for your thought process:

Question: the input question you must answer
Thought: you should always think about what to do
Action: the action to take, should be one of [{tool_names}]
Action Input: the input to the action
Observation: the result of the action
... (this Thought/Action/Action Input/Observation can repeat N times)
Thought: I now know the final answer
Final Answer: the final answer to the original input question

Begin!

Chat History:
{chat_history}

Question: {input}
Thought:{agent_scratchpad}
"""

prompt = PromptTemplate.from_template(prompt_template)

# 4. Create the agent
agent = create_react_agent(llm, tools, prompt)
master_agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True, # Set to True to see the agent's thought process
    handle_parsing_errors=True # Handles errors if the LLM output is not perfect
)

# You can test it by running this file directly
if __name__ == '__main__':
    print("Master Agent is running. Type 'exit' to quit.")
    while True:
        user_input = input("You: ")
        if user_input.lower() == 'exit':
            break
        response = master_agent_executor.invoke({"input": user_input, "chat_history": ""})
        print(f"Agent: {response['output']}")