from fastapi import FastAPI
app = FastAPI()
@app.get("/")
def root(): return {"msg": "抖音热门API"}
@app.get("/hot")
def hot_videos():
    return {"success": True, "videos": [
        {"title": "热门视频1", "likes": 100000, "author": "博主1"},
        {"title": "热门视频2", "likes": 80000, "author": "博主2"},
    ]}
@app.get("/comments")
def hot_comments():
    return {"success": True, "comments": ["评论1", "评论2"]}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
