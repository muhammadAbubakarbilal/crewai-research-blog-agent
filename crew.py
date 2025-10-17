import os
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process, LLM

# Load environment variables from .env (do NOT hard-code your API keys in source)
load_dotenv()

# Recommended: use a litellm-compatible model string so the provider is inferred correctly.
# For Gemini / Vertex models set the model as 'vertex_ai/gemini-1.5-flash' or set custom_llm_provider='vertex_ai'.
default_model = os.getenv("LLM_MODEL", "vertex_ai/gemini-1.5-flash")

# Decide provider and api_key to use.
# If the model references Gemini but Vertex ADC is not configured, prefer the
# Google AI Studio / Gemini route which accepts an API key (GEMINI_API_KEY).
llm_model = default_model
llm_api_key = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
llm_custom_provider = None

# Normalize model strings like 'vertex_ai/gemini-1.5-flash' or 'gemini/gemini-1.5-flash'
if "/" in llm_model:
    prefix, rest = llm_model.split("/", 1)
    if prefix in ("gemini", "google") or "gemini" in rest:
        # Use gemini provider (Google AI Studio) which accepts GEMINI_API_KEY
        llm_custom_provider = "gemini"
        llm_model = rest if prefix == "gemini" else rest
        # prefer explicit GEMINI_API_KEY if available
        llm_api_key = os.getenv("GEMINI_API_KEY") or llm_api_key
    elif prefix.startswith("vertex"):
        # Keep vertex model as-is. Vertex requires Application Default Credentials (ADC)
        # If GEMINI_API_KEY is present and the model targets Gemini, prefer gemini to avoid ADC.
        if "gemini" in rest and os.getenv("GEMINI_API_KEY"):
            llm_custom_provider = "gemini"
            llm_model = rest
            llm_api_key = os.getenv("GEMINI_API_KEY")
        else:
            llm_model = llm_model  # vertex_ai/...

# Initialize LLM using CrewAI's LLM class (LiteLLM-compatible).
# Pass custom_llm_provider for gemini to ensure litellm routes to Google AI Studio.
llm_kwargs = dict(model=llm_model, temperature=0.7, top_p=0.85)
if llm_api_key:
    llm_kwargs["api_key"] = llm_api_key
if llm_custom_provider:
    llm_kwargs["custom_llm_provider"] = llm_custom_provider

llm = LLM(**llm_kwargs)

# 🧠 Agents
researcher = Agent(
    role="Senior Research Analyst",
    goal="Uncover cutting-edge developments in {topic}",
    backstory=(
        "You work at a leading research institute. "
        "You excel at analyzing trends, synthesizing information from trusted sources, "
        "and delivering clear, factual summaries."
    ),
    verbose=True,
    allow_delegation=False,
    llm=llm,
)

writer = Agent(
    role="Content Writer",
    goal="Write an engaging, well-structured article on {topic}",
    backstory=(
        "You are a professional writer with a talent for turning complex ideas "
        "into clear, compelling, and reader-friendly articles for a broad audience."
    ),
    verbose=True,
    allow_delegation=False,
    llm=llm,
)

# 🧩 Tasks
research_task = Task(
    description=(
        "Conduct comprehensive research on the latest developments in {topic}. "
        "Focus on recent breakthroughs (last 1–2 years), key players, and future implications. "
        "Use reliable sources and avoid speculation. Summarize findings in clear bullet points."
    ),
    expected_output="A concise research summary with key facts, trends, and sources.",
    agent=researcher,
)

write_task = Task(
    description=(
        "Based on the research summary, write a polished, engaging article on {topic}. "
        "Structure it with an introduction, 2–3 main sections, and a conclusion. "
        "Keep the tone informative yet accessible to educated non-experts. "
        "Do not invent facts—only use information from the research."
    ),
    expected_output="A 600–800 word article in markdown format, ready for publishing.",
    agent=writer,
    output_file="gemini_article.md",
)

# 🚢 Crew
crew = Crew(
    agents=[researcher, writer],
    tasks=[research_task, write_task],
    process=Process.sequential,
    verbose=True,
)

# 🚀 Run
if __name__ == "__main__":
    topic = "sustainable AI development"
    print(f"Starting research and writing on: '{topic}'\n")
    try:
        result = crew.kickoff(inputs={"topic": topic})

        print("\n\nFinal Article:\n")
        print(result)
    except Exception as e:
        # Provide clearer guidance for common litellm/Google auth errors
        err_str = str(e)
        print("\n\nCrew run failed with an error:\n")
        print(err_str)
        print("\nHelpful next steps:\n")
        print("- If you're trying to use Google Vertex AI (Gemini) via Vertex, set up Application Default Credentials (ADC) or provide a service account JSON and set GOOGLE_APPLICATION_CREDENTIALS to its path. See: https://cloud.google.com/docs/authentication/external/set-up-adc")
        print("- To call Google AI Studio / Gemini using an API key, set GEMINI_API_KEY in your .env with a key that has access to the requested model (e.g. gemini-1.5-flash).")
        print("- If the model is not available for your account, change LLM_MODEL in .env to a model/version you have access to (try gemini-1.5-flash-002 or gemini-1.5-flash-latest), or switch to another provider like OpenAI by setting LLM_MODEL=openai/gpt-4o and providing OPENAI_API_KEY in your environment.")
        print("- After changing .env, restart the script so changes take effect.")
        # Re-raise for debugging if required
        raise