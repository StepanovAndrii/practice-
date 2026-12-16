from pydantic import BaseModel, ConfigDict
from datetime import datetime

class VocabularyItemBase(BaseModel):
    term: str
    translation: str | None

class VocabularyItemInputBase(BaseModel):
    model_config = ConfigDict(
        extra='forbid',
        str_strip_whitespace=True
    )

class VocabularyItemCreate(VocabularyItemBase, VocabularyItemInputBase):
    pass

class VocabularyItemResponse(VocabularyItemBase):
    model_config = ConfigDict(
        from_attributes=True
    )
    
    created_at: datetime

class VocabularyItemPartiallyUpdate(VocabularyItemInputBase):
    term: str | None = None
    translation: str | None = None