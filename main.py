import os
import uvicorn
from fastapi import FastAPI
from langfuse import Langfuse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from langchain_core.messages import SystemMessage, HumanMessage
from config.config import RequestObject
from MarketInsight.components.agent import agent
from MarketInsight.utils.logger import get_logger

logger = get_logger(__name__)
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Update with your Vercel URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

try:
    langfuse = Langfuse(
        public_key=os.getenv("LANGFUSE_PUBLIC_KEY"),
        secret_key=os.getenv("LANGFUSE_SECRET_KEY"),
        host=os.getenv("LANGFUSE_HOST")
    )
except Exception as e:
    logger.warning(f"Langfuse initialization warning: {e}")
    # Create a dummy langfuse object if connection fails
    class DummyLangfuse:
        def start_as_current_observation(self, **kwargs):
            class DummyContext:
                def __enter__(self):
                    return self
                def __exit__(self, *args):
                    pass
                def update(self, **kwargs):
                    pass
            return DummyContext()
    langfuse = DummyLangfuse()


@app.get("/")
async def root():
    """Root endpoint - returns API information"""
    return {
        "name": "MarketInsight API",
        "version": "1.0.0",
        "description": "AI-powered stock market analysis platform",
        "endpoints": {
            "health": "/health",
            "chat": "/api/chat",
            "docs": "/docs",
            "openapi": "/openapi.json"
        }
    }


@app.get("/health")
async def health_check():
    """Health check endpoint for service monitoring and keep-alive pings"""
    return {"status": "ok", "message": "Service is running"}


@app.post("/api/chat")
async def chat(request: RequestObject):
    config = {'configurable': {'thread_id': request.threadId}}
    async def generate():
        try:
            logger.info(f"Chat request received: {request.prompt.content}")
            
            full_response = ""
            try:
                logger.info("Starting agent invocation...")
                
                # Use invoke instead of stream for simpler handling
                result = agent.invoke(
                    {
                        'messages': [
                            SystemMessage(content="You are a professional stock market analyst. For every user query, first determine whether a relevant tool can provide accurate or real-time data. If an appropriate tool exists, you must use it before answering. If the user does not provide an exact stock ticker, use the available tool to identify or resolve the correct ticker when required. Only when no suitable tool applies should you respond using your own reasoning and general market knowledge. Never guess, assume, or fabricate any financial data."),
                            HumanMessage(content=request.prompt.content)
                        ]
                    },
                    config=config
                )
                
                # Extract the response from the result
                if isinstance(result, dict) and 'messages' in result and len(result['messages']) > 0:
                    last_message = result['messages'][-1]
                    if hasattr(last_message, 'content'):
                        full_response = last_message.content
                        yield full_response
                elif hasattr(result, 'content'):
                    # If result is directly an AIMessage
                    full_response = result.content
                    yield full_response
                else:
                    full_response = str(result)
                    yield full_response
                
                logger.info(f"Agent invocation completed. Response length: {len(full_response)}")
                
            except Exception as agent_error:
                logger.error(f"Agent error: {agent_error}", exc_info=True)
                # Check if it's an OpenAI connection error
                if "APIConnectionError" in str(type(agent_error)) or "Connection error" in str(agent_error):
                    error_msg = "⚠️ Unable to connect to OpenAI API. This is likely a network/firewall issue on your machine. The backend is running but cannot reach the OpenAI service. Please check your internet connection or firewall settings."
                else:
                    error_msg = f"Error processing request: {str(agent_error)}"
                yield error_msg
                full_response = error_msg
                
        except Exception as e:
            logger.error(f"Error in chat: {e}", exc_info=True)
            yield f"Error: {str(e)}"
    
    return StreamingResponse(generate(), media_type='text/event-stream',
        headers={
            'cache-control': 'no-cache, no-transform', 
            'connection': 'keep-alive',
            'Access-Control-Allow-Origin': '*',
            'Access-Control-Allow-Methods': 'GET, POST, OPTIONS',
            'Access-Control-Allow-Headers': 'Content-Type'
        })

if __name__ == '__main__':
    logger.info("App Initiated Successfully")
    uvicorn.run(app, host='0.0.0.0', port=8000)