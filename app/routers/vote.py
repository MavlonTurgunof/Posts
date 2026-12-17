from .. import models, schemas, utils, oauth2
from ..database import get_db
from fastapi import Depends, HTTPException, status, APIRouter
from sqlalchemy.orm import Session

router = APIRouter(
    prefix="/vote",
    tags=["Vote"]
)

@router.post("/", status_code=status.HTTP_201_CREATED, response_model=schemas.VoteOut)
def create_vote(vote: schemas.Vote, db: Session = Depends(get_db), current_user: models.User=Depends(oauth2.get_current_user)):
    post = db.query(models.Post).filter(models.Post.id == vote.post_id).first()
    
    if not post:
        raise HTTPException(status_code=404, detail=f"Post {vote.post_id} does not exist")
    
    vote_query = db.query(models.Votes).filter(models.Votes.post_id == vote.post_id, models.Votes.user_id == current_user.id)
    found_vote = vote_query.first()
    
    if vote.dir == 1:
        if found_vote:
            raise HTTPException(status_code=409, detail="You have already voted on this post")
        db.add(models.Votes(post_id=vote.post_id, user_id=current_user.id))
        db.commit()
        return {"message": "Successfully added vote"}

    if not found_vote:
        raise HTTPException(status_code=404, detail="Vote does not exist")
    vote_query.delete(synchronize_session=False)
    db.commit()
    return {"message": "Successfully deleted vote"}
        