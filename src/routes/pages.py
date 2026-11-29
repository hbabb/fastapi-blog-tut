from fastapi import APIRouter, HTTPException, Request
from starlette import status

from src.core.templating import templates
from src.sample_posts import posts

router = APIRouter(include_in_schema=False)


@router.get("/", name="home")
def home(request: Request):
    return templates.TemplateResponse(
        request,
        "home.html",
        {"posts": posts, "title": "Home"},
    )


@router.get("/posts", name="posts")
def all_posts(request: Request):
    return templates.TemplateResponse(
        request,
        "home.html",
        {"posts": posts, "title": "Posts"},
    )


@router.get("/posts/{post_id}", name="single post")
def post_page(request: Request, post_id: int):
    for post in posts:
        if post.get("id") == post_id:
            title = post["title"][:50]
            return templates.TemplateResponse(
                request,
                "post.html",
                {"post": post, "title": title},
            )
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")
