import logging

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
<<<<<<< HEAD
=======
from app.routes.youtube_routes import router as youtube_router
from app.routes.topic_routes import router as topic_router
from app.routes.comment_routes import router as comment_router

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s %(message)s"
)
>>>>>>> 4b68531 (aisum, keywords)

app = FastAPI()

# ✅ CORS FIX
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

<<<<<<< HEAD
# Dummy function (replace with your real YouTube logic)
def get_comments(url):
    # simulate comments safely
    return [{"comment": "sample"} for _ in range(100)]
=======
app.include_router(youtube_router)
app.include_router(topic_router)
app.include_router(comment_router)
>>>>>>> 4b68531 (aisum, keywords)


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
