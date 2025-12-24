from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text, Float, JSON
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.db.base import Base

class GeneratedIdea(Base):
    __tablename__ = "generated_ideas"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    title = Column(String, index=True)
    problem_statement = Column(Text)
    tech_stack = Column(JSON)
    feasibility_score = Column(Float)
    full_blueprint = Column(Text) # Markdown content
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    user = relationship("User", back_populates="ideas")
    refinements = relationship("IdeaRefinement", back_populates="idea")

class HackathonDatabase(Base):
    __tablename__ = "hackathon_database"

    id = Column(Integer, primary_key=True, index=True)
    project_name = Column(String, index=True)
    category = Column(String)
    tech_used = Column(JSON)
    awards_won = Column(String)
    github_url = Column(String)
    description = Column(Text)
    # Embeddings are usually stored in Vector DB (Pinecone), 
    # but we can store ID reference or raw vector here if using pgvector (using Pinecone as per request)

class IdeaRefinement(Base):
    __tablename__ = "idea_refinements"

    id = Column(Integer, primary_key=True, index=True)
    idea_id = Column(Integer, ForeignKey("generated_ideas.id"))
    version = Column(Integer)
    changes = Column(Text)
    user_feedback = Column(Text)
    refined_content = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    idea = relationship("GeneratedIdea", back_populates="refinements")
