from crewai import Agent, Task, Crew, Process
from langchain_community.tools import DuckDuckGoSearchRun
from crewai.tools import tool
from dotenv import load_dotenv
load_dotenv()

#Tool for web searching
@tool("search_tool")
def search(query: str):
    """
    Search the internet for recent news, professional achievements, 
    or general information about a specific person or company.
    """
    return DuckDuckGoSearchRun().run(query)
#search_tool = DuckDuckGoSearchRun()

# 1. Lead Researcher Agent

researcher = Agent(
    role='Lear Research Specialist',
    goal='Find recent significant news or professional achievements for {prospect_name} at {company}',
    backstory="""You are an expert at uncovering 'hooks'. You look for recent funding rounds,
    new product launches, or specific LinkedIn posts that show what a prospect cares about right now.""",
    tools=[search],
    allow_delegation=False,
    verbose=True
)


# 2. Strategy Analyst Agent
analyst = Agent(
    role='Sales Strategist',
    goal='Align company service with the prospect\'s recent news',
    backstory="""You take raw research and find the 'Why now?'. You map the prospect's
    challenges to our solution: {our_solution}.""",
    verbose=True
)


# 3. Outreach Copywriter Agent
writer = Agent(
    role='Expert Sales Copywriter',
    goal='Write a short, punchy, personalized email that gets a reply',
    backstory="""You hate 'spammy' emails. You write like a human. You never use 
    generic compliments. You lead with the research found by the team.""",
    verbose=True
)

# Defining the tasks of the agents

research_task = Task(
    description="Based on the research, identify how {our_solution} helps with this specific event.",
    expected_output="A summary of one specific news item or professional update.",
    agent=researcher
)

analyst_task = Task(
    description="Based on the research, identify how {our_solution} helps with this specific event.",
    expected_output="A 2-sentence value proposition tailored to the research.",
    agent=analyst
)

writing_task = Task(
    description="Write a 3-paragraph outreach email. Paragraph 1: The hook. Paragraph 2: The value. Paragraph 3: The Call to Action.",
    expected_output="A final draft of the personalized outreach email.",
    agent=writer,
    #output_json=True,
    human_input=True
)

# Running the agents

#Assemble the crew
sales_outreach_crew = Crew(
    agents=[researcher, analyst, writer],
    tasks=[research_task, analyst_task, writing_task],
    process=Process.sequential  #Tasks are done one after another

)

#Execute for a specific lead
result = sales_outreach_crew.kickoff(inputs={
    'prospect_name': 'Sarah Chen',
    'company': 'TechNova Robotics',
    'our_solution': 'AI-driven predictive maintenance for manufacturing'
})

print("\n\n##################################")
print("## Final Outreach Email")
print("######################################")
print(result)