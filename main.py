import logging

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# ✅ CORS FIX
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Dummy function (replace with your real YouTube logic)
def get_comments(url):
    # simulate comments safely
    return [{"comment": "sample"} for _ in range(100)]
=======
app.include_router(youtube_router)
app.include_router(topic_router)
app.include_router(comment_router)

app.include_router(router)



@app.get("/fetch-comments")
def fetch_comments(url: str):
    try:
        print("Received URL:", url)

        # ⚠️ LIMIT DATA TO PREVENT CRASH
        comments = get_comments(url)[:100]

        return {
            "message": "success",
            "total_comments": len(comments),
            "spam_comments": 10,   # replace with your logic
            "comments": comments
        }

    except Exception as e:
        print("ERROR:", str(e))

        return {
            "error": str(e),
            "total_comments": 0,
            "spam_comments": 0,
            "comments": []
        }
