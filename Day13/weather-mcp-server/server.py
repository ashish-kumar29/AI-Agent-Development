from fastmcp import FastMCP


mcp = FastMCP("Weather Server")

@mcp.tool()
def get_weather(city: str):
       """
       Return Weather of a city
       """
       weather_data = {
              "Delhi": "Sunny, 32 C",
              "Patna": "Cold, 10 C",
              "Bangalore": "Cloudy 21 C"
       }
       return weather_data.get(
              city, "weather info not available"
       )

@mcp.resource("weather://cities")
def available_cities():
       return """
       Available Cities:
       Delhi,
       Patna,
       Bangalore"""


if __name__=="__main__":
       print("Starting Weather mcp server....")
       mcp.run(
              transport="http",
              host="127.0.0.1",
              port=8000
       )