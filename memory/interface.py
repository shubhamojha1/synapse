from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional
from ..models import Memory

class MemoryInterface(ABC):
    """Abstract interface for memory storage and retrieval"""
    
    @abstractmethod
    def add(self, content: str, metadata: Optional[Dict[str, Any]] = None) -> Memory:
        """
        Add a memory to the store
        
        Args:
            content: The text content to store
            metadata: Optional metadata dictionary
            
        Returns:
            Memory object with generated ID and embedding
        """
        pass
    
    @abstractmethod
    def search(
        self,
        query: str,
        limit: int = 10,
        filters: Optional[Dict[str, Any]] = None
    ) -> List[Memory]:
        """
        Search for relevant memories
        
        Args:
            query: Search query string
            limit: Maximum number of results
            filters: Optional metadata filters
            
        Returns:
            List of Memory objects ranked by relevance
        """
        pass
    
    @abstractmethod
    def update(self, memory_id: str, content: Optional[str] = None, metadata: Optional[Dict[str, Any]] = None) -> Memory:
        """
        Update an existing memory
        
        Args:
            memory_id: ID of memory to update
            content: New content (if updating content)
            metadata: New metadata to merge
            
        Returns:
            Updated Memory object
        """
        pass
    
    @abstractmethod
    def delete(self, memory_id: str) -> bool:
        """
        Delete a memory
        
        Args:
            memory_id: ID of memory to delete
            
        Returns:
            True if deleted, False if not found
        """
        pass
    
    @abstractmethod
    def get_all(self) -> List[Memory]:
        """
        Get all memories
        
        Returns:
            List of all Memory objects
        """
        pass
    
    @abstractmethod
    def get(self, memory_id: str) -> Optional[Memory]:
        """
        Get a specific memory by ID
        
        Args:
            memory_id: ID of memory to retrieve
            
        Returns:
            Memory object or None if not found
        """
        pass