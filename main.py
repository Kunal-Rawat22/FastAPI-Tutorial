from fastapi import FastAPI
from typing import Optional
from pydantic import BaseModel
app = FastAPI()

@app.get("/blog")
def index(sort: Optional[str]=None, limit: int = 10, published: bool = True):
    return {"data": 'blog list', "limit": limit, "published": published, "sort": sort}

# By default first defined function will take precedence
# By default all path params are treated as string
# To specify type we can use type hinting
# Route matching is done in order of definition (top to bottom)
# Route with hardcoded paths should have higher precedence than those with dynamic path params, to acheive this we define hard-coded path first
# Entities can be defined using sqlalchemy models
# Schemas are defined using Pydantic models but they are COs and DTOs

class BlogModel(BaseModel):
    title: str
    body: str
    published: Optional[bool] = False

@app.get('/blog/unpublished')
def unpublished():
    return {"data": 'all unpublished blogs'}

@app.get('/blog/{id}')
def blog(id: int):
    return {"data": id}

@app.get('/blog/{id}')
def blog2(id: int):
    return {"edfv": id}

@app.get('/blog/{id}/comments')
def comments(id):
    return {"data": {'id': id, 'comments': ['comment1', 'comment2', 'comment3']}}

@app.get('/about')
def about():
    return {"data": 'about page'}

@app.post('/blog')
def create_blog(blog: BlogModel):
    return {"data": f'Blog titled {blog.title} has been created successfully!'}