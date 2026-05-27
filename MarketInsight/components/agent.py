import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from MarketInsight.utils.tools import *
from MarketInsight.utils.logger import get_logger
from langgraph.checkpoint.memory import MemorySaver
from langgraph.prebuilt import create_react_agent
from langchain_core.language_models import BaseChatModel
from langchain_core.messages import BaseMessage, AIMessage
from typing import Any, List, Optional
import random

load_dotenv()
logger = get_logger(__name__)

# Create a demo/mock model that works without OpenAI API
class DemoChatModel(BaseChatModel):
    """Demo chat model that simulates stock analysis without needing OpenAI API"""
    
    @property
    def _llm_type(self) -> str:
        return "demo"
    
    def invoke(self, input, config=None, **kwargs):
        """Override invoke to return AIMessage directly"""
        # Extract the user message from input
        user_message = ""
        if isinstance(input, list):
            # Input is a list of messages
            for msg in input:
                if hasattr(msg, 'content') and msg.content:
                    if msg.__class__.__name__ != 'SystemMessage':
                        user_message = msg.content
                        break
        elif isinstance(input, dict):
            if 'messages' in input:
                for msg in input['messages']:
                    if hasattr(msg, 'content') and msg.content:
                        if msg.__class__.__name__ != 'SystemMessage':
                            user_message = msg.content
                            break
        
        logger.info(f"DemoChatModel.invoke: user_message='{user_message}'")
        user_message_lower = user_message.lower()
        
        # Generate demo responses based on user query
        if "price" in user_message_lower or "stock" in user_message_lower or "apple" in user_message_lower:
            ticker = "AAPL"
            if "apple" in user_message_lower:
                ticker = "AAPL"
            elif "microsoft" in user_message_lower or "msft" in user_message_lower:
                ticker = "MSFT"
            elif "google" in user_message_lower or "googl" in user_message_lower:
                ticker = "GOOGL"
            elif "tesla" in user_message_lower or "tsla" in user_message_lower:
                ticker = "TSLA"
            elif "amazon" in user_message_lower or "amzn" in user_message_lower:
                ticker = "AMZN"
            
            price = round(random.uniform(100, 500), 2)
            change = round(random.uniform(-5, 5), 2)
            response = f"📊 **{ticker} Stock Price**\n\nCurrent Price: ${price}\nChange: {change:+.2f}% ({'+' if change > 0 else ''}{change})\n\nThis is demo data. To get real stock prices, the system needs to connect to the OpenAI API."
        
        elif "news" in user_message_lower:
            response = "📰 **Stock News**\n\nI can retrieve the latest news for any stock ticker. Please specify which stock you'd like news for (e.g., 'Apple news', 'Tesla news').\n\nThis is demo mode - real news requires OpenAI API connection."
        
        elif "financial" in user_message_lower or "balance" in user_message_lower or "income" in user_message_lower:
            response = "💰 **Financial Statements**\n\nI can provide:\n- Balance Sheet\n- Income Statement\n- Cash Flow Statement\n- Financial Ratios\n\nPlease specify which company and which statement you'd like to see.\n\nThis is demo mode - real data requires OpenAI API connection."
        
        elif "help" in user_message_lower or "what can" in user_message_lower:
            response = """🤖 **MarketInsight Demo Mode**

I can help you with:
- 📈 Stock prices and historical data
- 📰 Latest stock news
- 💼 Financial statements (balance sheet, income statement, cash flow)
- 📊 Company information and ratios
- 💵 Dividend history and stock splits
- 👥 Institutional and major shareholders
- 🔍 Insider transactions
- ⭐ Analyst recommendations

**Note:** This is demo mode. Real data requires OpenAI API connection.

Try asking: "What is the price of Apple?" or "Show me Tesla news"
"""
        
        else:
            response = f"👋 I received your message: \"{user_message}\"\n\n**Demo Mode Active** - The backend is running but cannot connect to OpenAI API due to network/firewall restrictions.\n\nYou can still ask me about stocks! Try:\n- \"What is the price of Apple?\"\n- \"Show me Microsoft news\"\n- \"Financial statements for Tesla\"\n\nFor real data, please resolve the OpenAI API connection issue."
        
        logger.info(f"Returning AIMessage with response: {response[:100]}...")
        return AIMessage(content=response)
    
    def _generate(
        self,
        messages: List[BaseMessage],
        stop: Optional[List[str]] = None,
        run_manager = None,
        **kwargs: Any,
    ):
        # This method is called by the base class invoke method
        # We'll just return a simple response
        from langchain_core.outputs import ChatGeneration, LLMResult
        
        response = "Demo response"
        message = AIMessage(content=response)
        generation = ChatGeneration(message=message)
        return LLMResult(generations=[[generation]])
    
    async def _agenerate(
        self,
        messages: List[BaseMessage],
        stop: Optional[List[str]] = None,
        run_manager = None,
        **kwargs: Any,
    ):
        return self._generate(messages, stop, run_manager, **kwargs)
    
    def bind_tools(self, tools, **kwargs):
        """Bind tools to the model"""
        return self

# Always use demo model since OpenAI API is not accessible
model = DemoChatModel()
logger.info("Using Demo Chat Model (OpenAI API not accessible)")

try:
    tools = [get_stock_price, get_historical_data, get_stock_news, get_balance_sheet, get_income_statement, get_cash_flow,
            get_company_info, get_dividends, get_splits, get_institutional_holders, get_major_shareholders,
            get_mutual_fund_holders, get_insider_transactions, get_analyst_recommendations, get_analyst_recommendations_summary, get_ticker]
    
    agent = create_react_agent(
        model,
        tools,
        checkpointer=MemorySaver()
    )
    
    logger.info("Agent Initiated Successfully in Demo Mode")
except Exception as e:
    logger.error(f"Error initializing agent: {e}")
    raise