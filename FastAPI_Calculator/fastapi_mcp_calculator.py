from fastapi import FastAPI
from fastapi_mcp import FastApiMCP
import uvicorn
#npx @modelcontextprotocol/inspector http://localhost:8001
#make sure to select streamable http transport in the inspector

#Build API first
app= FastAPI(title="Calculator API")

@app.post("/multiply")
def multiply(a: float, b: float) -> float:
    """Multiply two numbers and return the result."""
    result = a * b
    return result

@app.post("/add")
def add_numbers(x: float, y: float) -> float:
    """Add two numbers and return the result."""
    result = x + y
    return result

@app.post("/subtract")
def subtract(a: float, b: float) -> float:
    """Subtract two numbers and return the result."""
    result = a - b
    return result

@app.post("/divide")
def divide(a: float, b: float) -> float:
    """Divide two numbers and return the result."""
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    result = a / b
    return result

#Convert to MCP using FastMCP
mcp=FastApiMCP(app, name="Calculator MCP")
mcp.mount_http()

if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8001)