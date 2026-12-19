from pydantic import BaseModel, Field, field_validator

class StoryResponse(BaseModel): #usado para estruturar dados retornados pela api
    id: int 
    title: str 
    genre: str
    author: str
    readTime: str | int
    image: str
    imageAlt: str
    excerpt: str
    fullText: str

class StoryCreate(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    genre: str = Field(min_length=3, max_length=100)
    author: str = Field(min_length=3, max_length=100)
    readTime: str | int
    image: str
    imageAlt: str
    excerpt: str
    fullText: str

    @field_validator("title", "genre", "author")
    @classmethod
    def validate_text(cls, value):
        if not value.strip():
            raise ValueError("O campo não pode estar vazio.")

        return value.strip()

class StoryUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=3, max_length=100)
    genre: str | None = Field(default=None, min_length=3, max_length=100)
    author: str | None = Field(default=None, min_length=3, max_length=100)
    readTime: str | int | None = None
    image: str | None = None
    imageAlt: str | None = None
    excerpt: str | None = None
    fullText: str | None = None

