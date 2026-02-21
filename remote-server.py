from fastmcp import FastMCP

# Create MCP server
mcp = FastMCP("Hello World Server")


@mcp.tool
def hello_tool(name: str = "world") -> str:
    """
    Simple hello world tool.
    """
    return f"Hello, {name}! 👋"


@mcp.resource("hello://world")
def hello_resource() -> str:
    """
    Simple hello world resource.
    """
    return "This is the Hello World resource from your VPS."


@mcp.prompt
def hello_prompt() -> str:
    """
    Simple hello world prompt template.
    """
    return (
        "You are a helpful assistant.\n\n"
        "Say hello to the user in a creative and friendly way."
    )


if __name__ == "__main__":
    mcp.run(
        transport="http",
        host="0.0.0.0",
        port=8000,
    )
