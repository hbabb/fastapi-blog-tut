from fastapi import APIRouter, HTTPException, status

from src.sample_posts import posts

router = APIRouter()


@router.get("/api/posts", tags=["posts api"])
def get_posts():
    return posts


@router.get("/api/posts/{post_id}", tags=["single post"])
def get_post(post_id: int):
    for post in posts:
        if post.get("id") == post_id:
            return post
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")
