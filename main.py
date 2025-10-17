from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from crew_blog import generate_ai_blog
import markdown
import re
from datetime import datetime

app = FastAPI()
templates = Jinja2Templates(directory="templates")

def process_markdown_content(content):
    """Convert markdown content to HTML and clean it up."""
    if not content:
        return None
    
    # Convert to string if it's not already
    content_str = str(content)
    
    # Remove any markdown code block markers if present
    content_str = re.sub(r'^```markdown\s*', '', content_str, flags=re.MULTILINE)
    content_str = re.sub(r'^```\s*$', '', content_str, flags=re.MULTILINE)
    
    # Convert markdown to HTML
    html_content = markdown.markdown(content_str, extensions=['extra', 'codehilite'])
    
    return html_content

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request, "content": None})

@app.post("/generate", response_class=HTMLResponse)
async def generate_blog(request: Request):
    data = await request.form()
    topic = data.get("topic", "AI/ML/DL/LLM advancements")
    result = generate_ai_blog(topic)
    
    # Process the markdown content to HTML
    html_content = process_markdown_content(result)
    current_date = datetime.now().strftime("%B %d, %Y")
    
    return templates.TemplateResponse("index.html", {
        "request": request, 
        "content": html_content, 
        "topic": topic,
        "current_date": current_date
    })
