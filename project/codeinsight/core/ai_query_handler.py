"""
AI Query Handler - Combines codebase search with LLM to answer coding questions.
"""

from typing import Dict, Any, List, Optional
from pathlib import Path
import json
import numpy as np
import pickle
from sklearn.metrics.pairwise import cosine_similarity

from .llm_client import get_llm_client
from .codebase_analyzer import CodebaseAnalyzer
from .configuration import get_config_manager


class AIQueryHandler:
    """Handles AI-powered coding questions using codebase context."""
    
    def __init__(self, project_path: Optional[str] = None):
        """
        Initialize the AI query handler.
        
        Args:
            project_path: Path to project (uses current project if None)
        """
        self.llm_client = get_llm_client()
        self.config_manager = get_config_manager()
        
        if project_path:
            self.project_path = Path(project_path).resolve()
        else:
            current = self.config_manager.get_current_project()
            if current:
                self.project_path = Path(current)
            else:
                self.project_path = None
        
        self.analyzer = None
        if self.project_path:
            self.analyzer = CodebaseAnalyzer(str(self.project_path))
    
    def search_codebase(self, query: str, top_k: int = 5) -> List[Dict[str, Any]]:
        """
        Search the indexed codebase for relevant code chunks.
        
        Args:
            query: Search query
            top_k: Number of results to return
            
        Returns:
            List of relevant code chunks with metadata
        """
        if not self.analyzer:
            return []
        
        # Check if project is indexed
        stats = self.analyzer.get_project_stats()
        if not stats:
            return []
        
        try:
            # Load chunks
            chunks_file = self.analyzer.project_db_path / "chunks.json"
            with open(chunks_file, 'r') as f:
                chunks = json.load(f)
            
            # Load vectorizer
            vectorizer_file = self.analyzer.project_db_path / "vectorizer.pkl"
            with open(vectorizer_file, 'rb') as f:
                vectorizer = pickle.load(f)
            
            # Load embeddings
            embeddings_file = self.analyzer.project_db_path / "embeddings.npy"
            embeddings = np.load(embeddings_file)
            
            # Vectorize query
            query_vector = vectorizer.transform([query])
            
            # Calculate similarities
            similarities = cosine_similarity(query_vector, embeddings)[0]
            
            # Get top results
            top_indices = np.argsort(similarities)[::-1][:top_k]
            
            # Format results
            results = []
            for idx in top_indices:
                chunk = chunks[idx]
                results.append({
                    'content': chunk['content'],
                    'file_path': chunk['file_path'],
                    'source_path': chunk['file_path'],
                    'chunk_id': chunk['id'],
                    'chunk_index': chunk['chunk_index'],
                    'total_chunks': chunk['total_chunks'],
                    'extension': chunk['extension'],
                    'score': float(similarities[idx])
                })
            
            return results
            
        except Exception as e:
            print(f"Error searching codebase: {e}")
            return []
    
    def answer_question(self, question: str, use_codebase: bool = True) -> Dict[str, Any]:
        """
        Answer a coding question using LLM and optionally codebase context.
        
        Args:
            question: The coding question to answer
            use_codebase: Whether to use codebase context
            
        Returns:
            Dictionary with answer and metadata
        """
        # Search codebase for relevant context
        context_chunks = []
        if use_codebase and self.analyzer:
            context_chunks = self.search_codebase(question, top_k=5)
        
        # Build prompt
        if context_chunks:
            # Use RAG prompt with codebase context
            prompt = self._build_rag_prompt(question, context_chunks)
        else:
            # Use general coding assistant prompt
            prompt = self._build_general_prompt(question)
        
        # Get LLM response
        try:
            if not self.llm_client.check_ollama_server():
                return {
                    'answer': "⚠️ Ollama server is not running. Please start it with 'ollama serve'.",
                    'sources': [],
                    'has_context': False,
                    'error': True
                }
            
            response = self.llm_client.call_ollama_generate(prompt)
            
            return {
                'answer': response,
                'sources': context_chunks if context_chunks else [],
                'has_context': bool(context_chunks),
                'project': str(self.project_path) if self.project_path else None,
                'error': False
            }
            
        except Exception as e:
            return {
                'answer': f"❌ Error generating response: {e}",
                'sources': context_chunks if context_chunks else [],
                'has_context': bool(context_chunks),
                'error': True
            }
    
    def _build_rag_prompt(self, question: str, context_chunks: List[Dict[str, Any]]) -> str:
        """Build RAG prompt with codebase context."""
        # Format context
        context_parts = []
        for chunk in context_chunks:
            context_parts.append(
                f"File: {chunk['file_path']}\n"
                f"```{chunk['extension'].lstrip('.')}\n"
                f"{chunk['content']}\n"
                f"```"
            )
        
        context_text = "\n\n".join(context_parts)
        
        prompt = f"""You are CodeInsight, an AI coding assistant with access to the user's codebase.

CONTEXT FROM CODEBASE:
{context_text}

USER QUESTION:
{question}

INSTRUCTIONS:
1. Answer the question using the provided codebase context when relevant
2. Provide code examples and explanations
3. If the codebase context is relevant, reference specific files
4. If the question is general and context isn't helpful, provide a general answer
5. Be concise but complete
6. Use markdown formatting with code blocks

ANSWER:"""
        return prompt
    
    def _build_general_prompt(self, question: str) -> str:
        """Build general coding assistant prompt."""
        prompt = f"""You are CodeInsight, an AI coding assistant helping developers with their questions.

USER QUESTION:
{question}

INSTRUCTIONS:
1. Provide a clear, concise answer
2. Include code examples when appropriate
3. Use markdown formatting with code blocks
4. Explain concepts in a beginner-friendly way when needed
5. Suggest best practices

ANSWER:"""
        return prompt


def get_query_handler(project_path: Optional[str] = None) -> AIQueryHandler:
    """Get an AI query handler instance."""
    return AIQueryHandler(project_path)
