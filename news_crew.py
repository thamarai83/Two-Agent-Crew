import os
from dotenv import load_dotenv
from datetime import date

from crewai import Agent, Task, Crew, Process
from crewai_tools import SerperDevTool

# Load environment variables
load_dotenv()

# Validate API keys
if not os.getenv("OPENAI_API_KEY"):
    raise ValueError("OpenAI API key is missing")

if not os.getenv("SERPER_API_KEY"):
    raise ValueError("Serper API key is missing")

# Get today's date
today = date.today().isoformat()

# Initialize search tool
search = SerperDevTool()

print("API keys loaded successfully")
print("Today's date:", today)
print("Serper search tool initialized")

# Create Researcher Agent
researcher = Agent(
    role="Technology News Researcher",

    goal=f"Find the top 3 technology news stories for {today}",

    backstory=(
        "You are an experienced technology journalist "
        "with expertise in AI, software, cybersecurity "
        "and emerging technologies. You collect accurate "
        "and recent news from reliable sources."
    ),

    tools=[search],

    llm=os.getenv("MODEL", "openai/gpt-4o-mini"),

    allow_delegation=False,

    verbose=True
)

print("Researcher Agent created successfully")

# Create Writer Agent
writer = Agent(
    role="Technology Newsletter Writer",

    goal="Convert research findings into a five-line newsletter",

    backstory=(
        "You are an experienced newsletter editor. "
        "You simplify complex technology news into "
        "short and easy-to-understand sentences. "
        "You use only the research provided to you "
        "and never invent information."
    ),

    tools=[],

    llm=os.getenv("MODEL", "openai/gpt-4o-mini"),

    allow_delegation=False,

    verbose=True
)

print("Writer Agent created successfully")

# Task 1: Research today's technology news
find = Task(
    description=(
        f"Search the web for the top 3 technology news "
        f"stories published on {today}. "
        "Use the Serper search tool. "
        "Choose three different stories from reliable sources. "
        "Do not invent news or source links."
    ),

    expected_output=(
        "Exactly 3 technology news stories. "
        "For each story provide:\n"
        "1. Headline\n"
        "2. Short summary\n"
        "3. Published date\n"
        "4. Source name\n"
        "5. Source URL"
    ),

    agent=researcher
)

print("Research Task created successfully")
# Task 2: Write the newsletter
write = Task(
    description=(
        "Read the three technology news stories provided "
        "by the Researcher. Convert them into a concise "
        "newsletter using simple English. "
        "Use only the supplied research. "
        "Do not add unsupported information."
    ),

    expected_output=(
        "Return exactly 5 non-empty lines in this format:\n"
        "Tech in 5 lines\n"
        "1. First news story in one sentence\n"
        "2. Second news story in one sentence\n"
        "3. Third news story in one sentence\n"
        "Why it matters: One sentence explaining the impact\n"
        "Do not include blank lines or additional text."
    ),

    agent=writer,

    context=[find]
)

print("Writer Task created successfully")

# Create the Crew
crew = Crew(
    agents=[researcher, writer],
    tasks=[find, write],
    process=Process.sequential,
    verbose=True
)

print("Crew created successfully")
# Execute the Crew
print("\nStarting Tech Newsletter Crew...\n")

result = crew.kickoff()

# Display final output
print("\n===== FINAL NEWSLETTER =====\n")

print(result.raw)
# Validate newsletter output
lines = [
    line.strip()
    for line in result.raw.splitlines()
    if line.strip()
]

print("\n===== VALIDATION =====")

print("Expected lines: 5")
print("Actual lines:", len(lines))

if len(lines) == 5:
    print("PASS: Newsletter contains exactly 5 lines")
else:
    print("FAIL: Newsletter must contain exactly 5 lines")