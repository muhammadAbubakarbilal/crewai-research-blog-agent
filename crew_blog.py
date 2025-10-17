from crewai import Agent, Task, Crew, Process
from llm_config import gemini_llm

def generate_ai_blog(topic="AI/ML/DL/LLM advancements"):
    """Generate a blog post collaboratively using multiple Gemini-powered agents."""

    # Define agents
    researcher = Agent(
        role="AI News Researcher",
        goal=f"Find the latest trends and breakthroughs in {topic}.",
        backstory="An AI expert that reads research papers, news, and tech blogs.",
        verbose=False,
        llm=gemini_llm
    )

    writer = Agent(
        role="Technical Content Writer",
        goal="Write a well-structured blog summarizing research findings clearly and engagingly.",
        backstory="A professional writer with strong AI background.",
        verbose=False,
        llm=gemini_llm
    )

    # Define tasks
    research_task = Task(
        description=f"Research and list 3-5 trending developments related to {topic}. Provide short summaries with key insights.",
        expected_output="A numbered list with summaries and key insights.",
        agent=researcher,
    )

    writing_task = Task(
        description="Based on the research, write a cohesive, engaging 600-word blog article with title, intro, main sections, and conclusion.",
        expected_output="A complete blog article in markdown format.",
        agent=writer,
    )

    # Create Crew (Sequential Process)
    crew = Crew(
        agents=[researcher, writer],
        tasks=[research_task, writing_task],
        process=Process.sequential,
        verbose=False
    )

    # Run the crew
    result = crew.kickoff(inputs={"topic": topic})
    return result