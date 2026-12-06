from datetime import datetime
import random
import secrets
import string
from fastmcp import FastMCP


mcp = FastMCP(
       "Time Server"
)

@mcp.tool()
def current_time():
       """Return the current date and time"""
       return datetime.now().strftime("%d-%m-%Y %H:%M:%S")

@mcp.tool()
def roll_dice():
       "Return any value come after rolling 6 face dice"
       return random.randint(1,6)


@mcp.tool()
def generate_password(length=12):
       "Generate a secure password "
       characters = (
              string.ascii_letters +
              string.digits +
              string.punctuation
       )
       password = ""
       for _ in range(length):
              password += secrets.choice(characters)
       return password


if __name__ == "__main__":
       print("Starting MCP Server....")

       mcp.run()