import markdown
import re
from datetime import datetime
import os

def markdown_to_html():
    """Convert the generated markdown blog to a beautiful HTML page."""
    
    # Read the markdown file
    try:
        with open('gemini_article.md', 'r', encoding='utf-8') as f:
            markdown_content = f.read()
    except FileNotFoundError:
        print("gemini_article.md not found. Please run crew.py first to generate the blog.")
        return
    
    # Extract title from the first heading or use default
    title_match = re.search(r'^#\s+(.+)$', markdown_content, re.MULTILINE)
    title = title_match.group(1) if title_match else "AI Blog Article"
    
    # Convert markdown to HTML
    html_content = markdown.markdown(markdown_content, extensions=['extra', 'codehilite'])
    
    # Read the HTML template
    with open('blog_template.html', 'r', encoding='utf-8') as f:
        template = f.read()
    
    # Replace placeholders
    current_date = datetime.now().strftime("%B %d, %Y")
    html_output = template.replace('{{TITLE}}', title)
    html_output = html_output.replace('{{DATE}}', current_date)
    html_output = html_output.replace('{{CONTENT}}', html_content)
    
    # Save the final HTML file
    output_file = 'blog.html'
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(html_output)
    
    print(f"Beautiful blog page generated: {output_file}")
    print(f"Open {os.path.abspath(output_file)} in your browser to view!")

if __name__ == "__main__":
    markdown_to_html()