from fastapi import FastAPI, Depends, status, Response, HTTPException
from . import schemas, models
from .database import engine, SessionLocal
from sqlalchemy.orm import Session
from .hashing import Hash

app = FastAPI()

models.Base.metadata.create_all(engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/blog", status_code=status.HTTP_201_CREATED, tags=['blogs'])
def create_new_blog(request: schemas.blog, db: Session = Depends(get_db)):
    new_blog = models.Blog(title = request.title, body = request.body)
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog

@app.get("/blog", response_model=list[schemas.BlogResponseDTO], tags=['blogs'])
def get_all_blogs(db: Session = Depends(get_db)):
    list_all_blogs = db.query(models.Blog).all()
    return list_all_blogs

@app.get("/blog/{blog_id}", status_code=status.HTTP_200_OK, response_model=schemas.BlogResponseDTO, tags=['blogs'])
def get_blog_by_id(blog_id: int, response: Response, db: Session = Depends(get_db)):
    blog = db.query(models.Blog).filter(models.Blog.id==blog_id).first()
    if not blog:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'Blog with the id {blog_id} not found')
        # response.status_code = status.HTTP_404_NOT_FOUND
        # return {'detail': f'Blog with the id {blog_id} not found'}
    return blog

@app.delete("/blog/{blog_id}", status_code=status.HTTP_204_NO_CONTENT, tags=['blogs'])
def delete_blog_by_id(blog_id: int, db: Session = Depends(get_db)):
    blog = db.query(models.Blog).filter(models.Blog.id == blog_id)
    if not blog.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Blog with id {blog_id} not found")
    blog.delete(synchronize_session=False)
    db.commit()
    return "Deleted Successfully"

@app.put("/blog/{blog_id}", status_code=status.HTTP_202_ACCEPTED, tags=['blogs'])
def update_blog_by_id(blog_id: int, request: schemas.blog, db: Session = Depends(get_db)):
    old_blog = db.query(models.Blog).filter(models.Blog.id == blog_id)
    if not old_blog.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Blog with id {blog_id} not found")
    update_data = request.model_dump()
    old_blog.update(update_data, synchronize_session=False)
    db.commit()
    return "updated"



@app.post('/user', status_code=status.HTTP_201_CREATED, response_model=schemas.UserResponseDTO, tags=['users'])
def create_user(request: schemas.UserRequestCO, db: Session = Depends(get_db)):
    new_user = models.User(name = request.name, email = request.email, password = Hash.bcrypt(request.password))
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@app.get('/user/{user_id}', status_code=status.HTTP_200_OK, response_model=schemas.UserResponseDTO, tags=['users'])
def get_user_by_id(user_id: int, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"User with id {user_id} not found")
    return user
