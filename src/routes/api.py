from fastapi import APIRouter, HTTPException, status

from src.sample_posts import posts
from src.schemas.posts import PostCreate, PostResponse

router = APIRouter()


@router.get("/api/posts", tags=["all posts"], response_model=list[PostResponse])
def get_posts():
    return posts


@router.get("/api/posts/{post_id}", tags=["single post"], response_model=PostResponse)
def get_post(post_id: int):
    for post in posts:
        if post.get("id") == post_id:
            return post
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")


@router.post(
    "/api/posts",
    response_model=PostResponse,
    status_code=status.HTTP_201_CREATED,
    tags=["create post"],
)
def create_post(post: PostCreate):
    new_id = max(int(p["id"]) for p in posts) + 1 if posts else 1
    new_post = {
        "id": new_id,
        "author": post.author,
        "title": post.title,
        "content": post.content,
        "date_posted": "April 23, 2025",
    }
    posts.append(new_post)
    return new_post
