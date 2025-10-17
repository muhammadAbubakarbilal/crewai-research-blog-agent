import webbrowser
import os

def open_blog():
    """Open the generated blog in the default web browser."""
    blog_file = "blog.html"
    
    if os.path.exists(blog_file):
        file_path = os.path.abspath(blog_file)
        webbrowser.open(f"file://{file_path}")
        print(f"Opening blog in browser: {file_path}")
    else:
        print("blog.html not found. Please run crew.py first to generate the blog.")

if __name__ == "__main__":
    open_blog()