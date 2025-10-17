import uvicorn

if __name__ == "__main__":
    print("Starting AI Blog Generator Web Server...")
    print("Open your browser and go to: http://localhost:8000")
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)