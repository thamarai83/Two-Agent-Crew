import os
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, LLM

# Load environment variables
load_dotenv()

# Configure the AI model
llm = LLM(
    model=os.getenv("MODEL"),
    api_key=os.getenv("OPENAI_API_KEY"),
    temperature=0.3
)

# Get user input
city = input("Which city? ").strip()

while not city:
    print("Please enter a valid city name.")
    city = input("Which city? ").strip()

# Create Travel Planner Agent
planner = Agent(
    role="Travel Planner",

    goal="Recommend exactly three interesting tourist places "
         "to visit in the user's selected city.",

    backstory="You are an experienced travel guide with "
              "15 years of experience helping first-time "
              "tourists explore cities. You recommend popular "
              "attractions with simple descriptions and "
              "practical travel tips.",

    llm=llm,
    verbose=True,
    allow_delegation=False
)

# Create a Task
task = Task(
    description=(
        "Recommend exactly 3 popular tourist places "
        "to visit in {city}. "
        "Provide a short description and one practical "
        "travel tip for each place."
    ),

    expected_output=(
        "A numbered list of exactly 3 tourist places. "
        "Each item must contain the place name, "
        "a short description and one travel tip. "
        "Do not include an introduction or conclusion."
    ),

    agent=planner
)

# Create Crew
crew = Crew(
    agents=[planner],
    tasks=[task],
    verbose=True
)

# Execute Crew
result = crew.kickoff(
    inputs={"city": city}
)

# Print final result
print("\n===== TRAVEL RECOMMENDATIONS =====\n")
print(result)
print("Task created successfully.")