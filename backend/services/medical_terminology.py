"""
Medical terminology explanation service.

Explains complex medical terms and concepts found in research articles.
"""
import logging
from typing import Dict, List, Optional
from services.llm_service import LLMService

logger = logging.getLogger(__name__)


class MedicalTerminologyService:
    """Service for explaining medical terminology."""
    
    def __init__(self, llm_service: LLMService):
        self.llm_service = llm_service
        self.medical_glossary = {}  # Could be loaded from a medical dictionary
    
    async def explain_term(self, term: str, context: Optional[str] = None) -> Dict:
        """
        Explain a medical term or concept.
        
        Args:
            term: Medical term to explain
            context: Optional context from the article
            
        Returns:
            Dictionary with explanation, examples, and related terms
        """
        prompt = f"""Explain the following medical term in simple, clear language:
Term: {term}

{f'Context from research article: {context}' if context else ''}

Please provide:
1. A clear definition
2. Why it's important in medical research
3. Common usage examples
4. Related terms or concepts"""
        
        try:
            explanation = await self.llm_service.generate_with_ollama(
                prompt=prompt,
                system_prompt="You are a medical educator. Explain complex medical terms clearly and accurately."
            )
            
            return {
                "term": term,
                "explanation": explanation,
                "context": context
            }
        except Exception as e:
            logger.error(f"Error explaining term: {e}")
            return {
                "term": term,
                "explanation": f"Unable to explain {term} at this time.",
                "context": context
            }
    
    async def explain_abstract(self, abstract: str) -> Dict:
        """
        Explain complex concepts in an abstract.
        
        Args:
            abstract: Research abstract text
            
        Returns:
            Dictionary with simplified explanation and key terms
        """
        prompt = f"""Analyze this medical research abstract and provide:
1. A simplified summary in plain language
2. Key medical terms that need explanation
3. Main findings and their significance

Abstract:
{abstract}"""
        
        try:
            explanation = await self.llm_service.generate_with_ollama(
                prompt=prompt,
                system_prompt="You are a medical research translator. Make complex research accessible to non-experts while maintaining accuracy."
            )
            
            return {
                "original_abstract": abstract,
                "simplified_explanation": explanation
            }
        except Exception as e:
            logger.error(f"Error explaining abstract: {e}")
            return {
                "original_abstract": abstract,
                "simplified_explanation": "Unable to generate explanation at this time."
            }
    
    def extract_medical_terms(self, text: str) -> List[str]:
        """
        Extract medical terms from text.
        
        This is a simplified version - could be enhanced with NER models.
        """
        # Basic keyword extraction - could use spaCy with medical NER
        # For now, return empty list - LLM can identify terms
        return []

