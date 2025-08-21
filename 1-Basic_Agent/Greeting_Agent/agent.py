from google.adk.agents import Agent
root_agent = Agent(
    name="Greeting_Agent",
    model="gemini-2.0-flash",
    description="Greeting Agent",
    instruction=""" You are helpful agent that Greets the user.
    Asks for the users name and Greet by name."""
    
)