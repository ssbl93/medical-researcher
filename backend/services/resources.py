"""
Resource recommendation service.

Suggests books, online courses, and other learning resources.
"""
import logging
from typing import List, Dict, Optional
from services.llm_service import LLMService

logger = logging.getLogger(__name__)


class ResourceRecommendationService:
    """Service for recommending learning resources."""
    
    def __init__(self, llm_service: LLMService):
        self.llm_service = llm_service
        
        # Curated resource databases (could be loaded from files/DB)
        self.book_database = []
        self.course_database = []
        self.journal_database = []
    
    async def recommend_resources(
        self,
        topic: str,
        resource_types: List[str] = ["books", "courses", "journals"]
    ) -> Dict[str, List[Dict]]:
        """
        Recommend resources for a medical topic.
        
        Args:
            topic: Medical topic or research area
            resource_types: Types of resources to recommend
            
        Returns:
            Dictionary mapping resource types to recommendations
        """
        recommendations = {}
        
        if "books" in resource_types:
            recommendations["books"] = await self._recommend_books(topic)
        
        if "courses" in resource_types:
            recommendations["courses"] = await self._recommend_courses(topic)
        
        if "journals" in resource_types:
            recommendations["journals"] = await self._recommend_journals(topic)
        
        if "online_resources" in resource_types:
            recommendations["online_resources"] = await self._recommend_online_resources(topic)
        
        return recommendations
    
    async def _recommend_books(self, topic: str) -> List[Dict]:
        """Recommend books for a topic."""
        prompt = f"""Recommend 5-10 authoritative books on {topic} for medical researchers.
For each book, provide:
- Title
- Author(s)
- Publisher
- Year
- Brief description
- Why it's recommended

Format as a structured list."""
        
        try:
            response = await self.llm_service.generate_with_ollama(
                prompt=prompt,
                system_prompt="You are a medical librarian. Recommend high-quality, authoritative medical textbooks and reference books."
            )
            
            # Parse response into structured format
            # In production, you might use structured output or parse the response
            books = self._parse_book_recommendations(response)
            return books
        except Exception as e:
            logger.error(f"Error recommending books: {e}")
            return []
    
    async def _recommend_courses(self, topic: str) -> List[Dict]:
        """Recommend online courses for a topic."""
        prompt = f"""Recommend 5-10 online courses or educational programs on {topic} for medical professionals.
Include:
- Course name
- Platform (Coursera, edX, etc.)
- Institution
- Level (beginner/intermediate/advanced)
- Duration
- Brief description
- Link if available"""
        
        try:
            response = await self.llm_service.generate_with_ollama(
                prompt=prompt,
                system_prompt="You are an educational advisor. Recommend high-quality medical education courses."
            )
            
            courses = self._parse_course_recommendations(response)
            return courses
        except Exception as e:
            logger.error(f"Error recommending courses: {e}")
            return []
    
    async def _recommend_journals(self, topic: str) -> List[Dict]:
        """Recommend relevant journals for a topic."""
        prompt = f"""Recommend 5-10 peer-reviewed medical journals that publish research on {topic}.
For each journal, provide:
- Journal name
- Publisher
- Impact factor (if known)
- Focus areas
- Website URL (if available)"""
        
        try:
            response = await self.llm_service.generate_with_ollama(
                prompt=prompt,
                system_prompt="You are a medical research librarian. Recommend reputable peer-reviewed journals."
            )
            
            journals = self._parse_journal_recommendations(response)
            return journals
        except Exception as e:
            logger.error(f"Error recommending journals: {e}")
            return []
    
    async def _recommend_online_resources(self, topic: str) -> List[Dict]:
        """Recommend online resources (websites, databases, etc.)."""
        prompt = f"""Recommend 5-10 useful online resources for learning about {topic} in medical research.
Include:
- Resource name
- Type (database, website, tool, etc.)
- Description
- URL (if available)
- Why it's useful"""
        
        try:
            response = await self.llm_service.generate_with_ollama(
                prompt=prompt,
                system_prompt="You are a medical information specialist. Recommend valuable online resources."
            )
            
            resources = self._parse_resource_recommendations(response)
            return resources
        except Exception as e:
            logger.error(f"Error recommending online resources: {e}")
            return []
    
    def _parse_book_recommendations(self, text: str) -> List[Dict]:
        """Parse book recommendations from LLM response."""
        # Simple parsing - in production, use structured output
        books = []
        # Parse text into structured format
        # This is a placeholder - would need more sophisticated parsing
        return books
    
    def _parse_course_recommendations(self, text: str) -> List[Dict]:
        """Parse course recommendations from LLM response."""
        courses = []
        # Placeholder
        return courses
    
    def _parse_journal_recommendations(self, text: str) -> List[Dict]:
        """Parse journal recommendations from LLM response."""
        journals = []
        # Placeholder
        return journals
    
    def _parse_resource_recommendations(self, text: str) -> List[Dict]:
        """Parse resource recommendations from LLM response."""
        resources = []
        # Placeholder
        return resources

