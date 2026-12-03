from pydantic import BaseModel,Field

class LogCreate(BaseModel):
    topic: str = Field(..., min_length=1, examples=["spending time with my love"])
    minutes: int = Field(..., gt=0, examples=[60])
    category: str = Field( default='general', examples=["relationship"])

class LogUpdate(BaseModel):
    topic: str | None = Field( default=None, min_length=1)
    minutes: int | None = Field( default=None, gt=0)
    category: str | None = None