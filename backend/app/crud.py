from sqlalchemy.orm import Session
from app import models, schemas
from app.auth import get_password_hash

# User CRUD
def create_user(db: Session, user: schemas.UserCreate):
    print(f"=== CREATE USER START ===")
    print(f"Username: {user.username}")
    print(f"Email: {user.email}")
    
    try:
        hashed_password = get_password_hash(user.password)
        print(f"Password hashed successfully")
        
        db_user = models.User(
            email=user.email,
            username=user.username,
            hashed_password=hashed_password
        )
        print(f"User model created")
        
        db.add(db_user)
        print(f"User added to session")
        
        db.commit()
        print(f"Committed to database")
        
        db.refresh(db_user)
        print(f"User created with ID: {db_user.id}")
        print(f"=== CREATE USER SUCCESS ===")
        
        return db_user
        
    except Exception as e:
        print(f"=== ERROR ===")
        print(f"Error type: {type(e).__name__}")
        print(f"Error message: {str(e)}")
        import traceback
        traceback.print_exc()
        print(f"=== END ERROR ===")
        db.rollback()
        raise

def get_user_by_username(db: Session, username: str):
    return db.query(models.User).filter(models.User.username == username).first()

def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()

# Project CRUD
def create_project(db: Session, project: schemas.ProjectCreate, user_id: int):
    db_project = models.Project(
        user_id=user_id,
        title=project.title,
        document_type=project.document_type,
        topic=project.topic,
        structure=project.structure
    )
    db.add(db_project)
    db.commit()
    db.refresh(db_project)
    return db_project

def get_user_projects(db: Session, user_id: int):
    return db.query(models.Project).filter(models.Project.user_id == user_id).all()

def get_project(db: Session, project_id: int, user_id: int):
    return db.query(models.Project).filter(
        models.Project.id == project_id,
        models.Project.user_id == user_id
    ).first()

# Section CRUD
def create_section(db: Session, project_id: int, title: str, order: int):
    db_section = models.Section(
        project_id=project_id,
        title=title,
        order=order
    )
    db.add(db_section)
    db.commit()
    db.refresh(db_section)
    return db_section

def update_section_content(db: Session, section_id: int, content: str):
    section = db.query(models.Section).filter(models.Section.id == section_id).first()
    if section:
        section.content = content
        db.commit()
        db.refresh(section)
    return section

def get_section(db: Session, section_id: int):
    return db.query(models.Section).filter(models.Section.id == section_id).first()

# Refinement CRUD
def create_refinement(db: Session, section_id: int, prompt: str, old_content: str, new_content: str):
    db_refinement = models.Refinement(
        section_id=section_id,
        prompt=prompt,
        old_content=old_content,
        new_content=new_content
    )
    db.add(db_refinement)
    db.commit()
    db.refresh(db_refinement)
    return db_refinement

# Feedback CRUD
def create_feedback(db: Session, feedback: schemas.FeedbackCreate):
    db_feedback = models.Feedback(
        section_id=feedback.section_id,
        feedback_type=feedback.feedback_type,
        comment=feedback.comment
    )
    db.add(db_feedback)
    db.commit()
    db.refresh(db_feedback)
    return db_feedback