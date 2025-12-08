from .interface import MemoryInterface
from ..models import Memory
from typing import Dict, List, Optional, Any
import uuid
from datetime import datetime


class LocalMemoryAdapter(MemoryInterface):
    """In-memory storage for testing and development"""

    def __init__(self):
        self.memories: Dict[str, Memory] = {}

    def add(self, content: str, metadata: Optional[Dict[str, Any]] = None) -> Memory:
        """Add memory to local storage"""
        memory_id = str(uuid.uuid4())
        memory = Memory(
            id=memory_id,
            content=content,
            metadata=metadata or {},
            created_at=datetime.now(),
            updated_at=datetime.now(),
        )
        self.memories[memory_id] = memory
        return memory

    def search(
        self, query: str, limit: int = 10, filters: Optional[Dict[str, Any]] = None
    ) -> List[Memory]:
        """
        Simple keyword-based search
        Ranks by number of query term matches
        """
        query_terms = set(query.lower().split())
        results = []

        for memory in self.memories.values():
            # Apply filters if provided
            if filters:
                if not all(memory.metadata.get(k) == v for k, v in filters.items()):
                    continue

            # Simple relevance scoring
            content_terms = set(memory.content.lower().split())
            matches = len(query_terms & content_terms)

            if matches > 0:
                results.append((matches, memory))

        # Sort by relevance and return top results
        results.sort(reverse=True, key=lambda x: x[0])
        return [mem for _, mem in results[:limit]]

    def update(
        self,
        memory_id: str,
        content: Optional[str] = None,
        metadata: Optional[Dict[str, Any]] = None,
    ) -> Memory:
        """Update existing memory"""
        if memory_id not in self.memories:
            raise ValueError(f"Memory {memory_id} not found")

        memory = self.memories[memory_id]

        if content is not None:
            memory.content = content

        if metadata is not None:
            memory.metadata.update(metadata)

        memory.updated_at = datetime.utcnow()
        return memory

    def delete(self, memory_id: str) -> bool:
        """Delete memory"""
        if memory_id in self.memories:
            del self.memories[memory_id]
            return True
        return False

    def get_all(self) -> List[Memory]:
        """Get all memories"""
        return list(self.memories.values())

    def get(self, memory_id: str) -> Optional[Memory]:
        """Get specific memory"""
        return self.memories.get(memory_id)
