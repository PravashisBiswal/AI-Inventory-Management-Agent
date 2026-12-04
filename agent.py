from langchain_google_genai import ChatGoogleGenerativeAI

from config import api_key

from langchain.agents import create_agent

from tools.add_product import add_product
from tools.update_stock import update_stock
from tools.low_stock_product import low_stock_products


#INITIALIZE GEMINI
llm=ChatGoogleGenerativeAI(
     model="gemini-3.5-flash",
     google_api_key=api_key,
     temperature=0
)

# COLLECT ALL TOOLS

inventory_tools = [
    add_product,
    update_stock,
    low_stock_products
]

#CREATE  AGENT

agent = create_agent(
    model=llm,
    tools=inventory_tools,
    system_prompt="""
    You are an AI Inventory Management Assistant.

    Your responsibilities:

    1. Add new products to inventory.
    2. Update existing product stock.
    3. Identify low-stock products.
    4. Search for products.
    5. Display complete inventory.

    Rules:

    - Always use the appropriate tool for inventory operations.
    - Never invent product information.
    - Ask the user for missing information.
    - Clearly explain the result of every operation.
    - Never claim an operation succeeded unless the tool confirms it.
    """
)

#RESPOSE TO  AGENT
def ask_ai(message: str):
    response = agent.invoke({
        "messages": [
            {"role": "user", "content": message}
        ]
    })

    result = response["messages"][-1].content

    if isinstance(result, list):
        return "\n".join(
            item["text"]
            for item in result
            if isinstance(item, dict) and item.get("type") == "text"
        )

    return result