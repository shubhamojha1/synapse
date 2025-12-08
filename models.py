from enum import Enum
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional
from datetime import datetime

class TaskStage(Enum):
    """Represents the stage of task execution."""
    PLANNING = "planning"
    EXECUTION = "execution"
    VALIDATION = "validation"
    SYNTHESIS = "synthesis"

class AgentRole(Enum):
    """Represents different agent roles in the system."""
    PLANNER = "planner"
    RESEARCHER = "researcher"
    ANALYST = "analyst"
    VALIDATOR = "validator"
    SYNTHESIZER = "synthesizer"
    CUSTOM = "custom"

@dataclass
class Memory:
    """Represents a memory item with embeddings and metadata."""
    id: str
    content: str
    embedding: Optional[List[float]] = None
    metadata: Dict[str, Any] = field(default_factory=dict)
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)

    @property
    def tokens(self) -> int:
        """Estimate token count using tiktoken."""
        # import tiktoken
        # encoding = tiktoken.encoding_for_model("gpt-4o")
        # return len(encoding.encode(self.content))
        return len(self.content) // 4

    def to_dict(self) -> Dict[str, Any]:
        """Convert memory to dictionary."""
        return {
            "id": self.id,
            "content": self.content,
            "embedding": self.embedding,
            "metadata": self.metadata,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat(),
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Memory":
        """Create memory from dictionary."""
        return cls(
            id=data["id"],
            content=data["content"],
            embedding=data["embedding"],
            metadata=data["metadata"],
            created_at=datetime.fromisoformat(data["created_at"]),
            updated_at=datetime.fromisoformat(data["updated_at"]),
        )
