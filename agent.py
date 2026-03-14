# AI reasoning logic

import os 
from langchain_classic.agents import AgentExecutor, create_tool_calling_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from tools import search_tool
from dotenv import load_dotenv

load_dotenv()


llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("GEMINI_API_KEY"),
    temperature=0.7
)

tools = [search_tool]

# Create prompt template for tool-calling agent
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful AI assistant that helps users find job listings and salary information. Use the available tools to search for jobs when needed."),
    ("human", "{input}"),
    ("placeholder", "{agent_scratchpad}"),
])

# Create the agent using native tool calling (works with Gemini models)
agent = create_tool_calling_agent(llm, tools, prompt)

# Create agent executor
agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,
    handle_parsing_errors=True
)

def run_agent(query):
    """Run the AI agent with the given query"""
    result = agent_executor.invoke({"input": query})
    return result["output"]