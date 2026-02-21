import asyncio
from fastmcp import Client


async def main():
    async with Client("http://127.0.0.1:8000/mcp/"):
        print("Connected successfully!")


if __name__ == "__main__":
    asyncio.run(main())
