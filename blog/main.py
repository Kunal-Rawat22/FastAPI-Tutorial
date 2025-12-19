from fastapi import FastAPI, Depends, status, Response, HTTPException
from . import schemas
from . import models
from .database import engine, SessionLocal
from sqlalchemy.orm import Session

app = FastAPI()

models.Base.metadata.create_all(engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/blog", status_code=status.HTTP_201_CREATED)
def create_new_blog(request: schemas.blog, db: Session = Depends(get_db)):
    new_blog = models.Blog(title = request.title, body = request.body)
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog

@app.get("/blog")
def get_all_blogs(db: Session = Depends(get_db)):
    list_all_blogs = db.query(models.Blog).all()
    return list_all_blogs

@app.get("/blog/{blog_id}", status_code=status.HTTP_200_OK)
def get_blog_by_id(blog_id: int, response: Response, db: Session = Depends(get_db)):
    blog = db.query(models.Blog).filter(models.Blog.id==blog_id).first()
    if not blog:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'Blog with the id {blog_id} not found')
    return blog

@app.delete("/blog/{blog_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_by_id(blog_id: int, db: Session = Depends(get_db)):
    db.query(models.Blog).filter(models.Blog.id == blog_id).delete(synchronize_session=False)
    db.commit()
    return "Deleted Successfully"

