"""
Codebase Analyzer - Index and analyze project directories for AI assistance.
"""

import json
import pickle
from pathlib import Path
from typing import List, Dict, Any, Optional
import hashlib
from datetime import datetime
from sklearn.feature_extraction.text import TfidfVectorizer
import numpy as np

from .embedder import chunk_text
from .performance_monitoring import timed_operation


class CodebaseAnalyzer:
    """Analyzes and indexes codebases for AI-powered assistance."""
    
    # Supported file extensions
    SUPPORTED_EXTENSIONS = {
        '.py', '.js', '.jsx', '.ts', '.tsx', '.java', '.c', '.cpp', '.h', '.hpp',
        '.cs', '.go', '.rb', '.php', '.swift', '.kt', '.rs', '.scala', '.r',
        '.html', '.css', '.scss', '.sass', '.vue', '.svelte',
        '.json', '.yaml', '.yml', '.toml', '.xml',
        '.md', '.txt', '.rst',
        '.sql', '.sh', '.bash', '.ps1',
    }
    
    # Directories to ignore
    IGNORE_DIRS = {
        'node_modules', '__pycache__', '.git', '.svn', '.hg',
        'venv', 'env', '.env', 'virtualenv',
        'build', 'dist', 'target', 'out', 'bin',
        '.idea', '.vscode', '.vs',
        'coverage', '.coverage', '.pytest_cache', '.mypy_cache',
        'vendor', 'packages',
    }
    
    def __init__(self, project_path: str, db_dir: str = "data/db/projects"):
        """
        Initialize the codebase analyzer.
        
        Args:
            project_path: Path to the project directory
            db_dir: Directory to store indexed data
        """
        self.project_path = Path(project_path).resolve()
        if not self.project_path.exists():
            raise ValueError(f"Project path does not exist: {project_path}")
        
        self.db_dir = Path(db_dir)
        self.db_dir.mkdir(parents=True, exist_ok=True)
        
        # Generate unique project ID based on path
        self.project_id = hashlib.md5(str(self.project_path).encode()).hexdigest()[:12]
        self.project_db_path = self.db_dir / self.project_id
        self.project_db_path.mkdir(parents=True, exist_ok=True)
    
    def should_ignore_file(self, file_path: Path) -> bool:
        """Check if file should be ignored during indexing."""
        # Check if in ignored directory
        for part in file_path.parts:
            if part in self.IGNORE_DIRS:
                return True
        
        # Check file extension
        if file_path.suffix not in self.SUPPORTED_EXTENSIONS:
            return True
        
        # Ignore very large files (>1MB)
        try:
            if file_path.stat().st_size > 1024 * 1024:
                return True
        except:
            return True
        
        return False
    
    @timed_operation(operation="scan_project")
    def scan_project(self) -> List[Dict[str, Any]]:
        """
        Scan the project directory and collect all relevant files.
        
        Returns:
            List of file metadata dictionaries
        """
        files_data = []
        
        for file_path in self.project_path.rglob('*'):
            if not file_path.is_file():
                continue
            
            if self.should_ignore_file(file_path):
                continue
            
            try:
                # Read file content
                with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                    content = f.read()
                
                # Get relative path from project root
                relative_path = file_path.relative_to(self.project_path)
                
                files_data.append({
                    'path': str(relative_path),
                    'full_path': str(file_path),
                    'extension': file_path.suffix,
                    'size': file_path.stat().st_size,
                    'content': content,
                    'modified': datetime.fromtimestamp(file_path.stat().st_mtime).isoformat()
                })
            except Exception as e:
                # Skip files we can't read
                continue
        
        return files_data
    
    @timed_operation(operation="create_chunks")
    def create_chunks(self, files_data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Create text chunks from file contents.
        
        Args:
            files_data: List of file metadata
            
        Returns:
            List of chunk dictionaries
        """
        chunks = []
        chunk_id = 0
        
        for file_data in files_data:
            content = file_data['content']
            file_path = file_data['path']
            
            # Create chunks from file content
            file_chunks = chunk_text(content, max_tokens=500)
            
            for i, chunk_text_content in enumerate(file_chunks):
                chunks.append({
                    'id': chunk_id,
                    'file_path': file_path,
                    'chunk_index': i,
                    'total_chunks': len(file_chunks),
                    'content': chunk_text_content,
                    'extension': file_data['extension'],
                    'file_size': file_data['size']
                })
                chunk_id += 1
        
        return chunks
    
    @timed_operation(operation="create_embeddings")
    def create_embeddings(self, chunks: List[Dict[str, Any]]) -> tuple:
        """
        Create TF-IDF embeddings for chunks.
        
        Args:
            chunks: List of chunk dictionaries
            
        Returns:
            Tuple of (vectorizer, embeddings_matrix)
        """
        # Extract chunk texts
        chunk_texts = [chunk['content'] for chunk in chunks]
        
        # Create TF-IDF vectorizer
        vectorizer = TfidfVectorizer(
            max_features=5000,
            ngram_range=(1, 2),
            stop_words='english'
        )
        
        # Create embeddings
        embeddings = vectorizer.fit_transform(chunk_texts)
        
        return vectorizer, embeddings
    
    @timed_operation(operation="index_project")
    def index_project(self, force_reindex: bool = False) -> Dict[str, Any]:
        """
        Index the entire project.
        
        Args:
            force_reindex: Force reindexing even if index exists
            
        Returns:
            Indexing statistics
        """
        # Check if already indexed
        metadata_file = self.project_db_path / "metadata.json"
        if metadata_file.exists() and not force_reindex:
            with open(metadata_file, 'r') as f:
                metadata = json.load(f)
            return {
                'status': 'already_indexed',
                'project_id': self.project_id,
                'indexed_at': metadata.get('indexed_at'),
                'total_files': metadata.get('total_files'),
                'total_chunks': metadata.get('total_chunks')
            }
        
        # Scan project
        files_data = self.scan_project()
        
        # Create chunks
        chunks = self.create_chunks(files_data)
        
        # Create embeddings
        vectorizer, embeddings = self.create_embeddings(chunks)
        
        # Save to disk
        # Save chunks
        chunks_file = self.project_db_path / "chunks.json"
        with open(chunks_file, 'w', encoding='utf-8') as f:
            json.dump(chunks, f, indent=2)
        
        # Save vectorizer
        vectorizer_file = self.project_db_path / "vectorizer.pkl"
        with open(vectorizer_file, 'wb') as f:
            pickle.dump(vectorizer, f)
        
        # Save embeddings
        embeddings_file = self.project_db_path / "embeddings.npy"
        np.save(embeddings_file, embeddings.toarray())
        
        # Save metadata
        metadata = {
            'project_path': str(self.project_path),
            'project_id': self.project_id,
            'indexed_at': datetime.now().isoformat(),
            'total_files': len(files_data),
            'total_chunks': len(chunks),
            'file_types': list(set(f['extension'] for f in files_data))
        }
        with open(metadata_file, 'w', encoding='utf-8') as f:
            json.dump(metadata, f, indent=2)
        
        return {
            'status': 'indexed',
            'project_id': self.project_id,
            'project_path': str(self.project_path),
            'total_files': len(files_data),
            'total_chunks': len(chunks),
            'file_types': metadata['file_types']
        }
    
    def get_project_stats(self) -> Optional[Dict[str, Any]]:
        """Get statistics about indexed project."""
        metadata_file = self.project_db_path / "metadata.json"
        if not metadata_file.exists():
            return None
        
        with open(metadata_file, 'r') as f:
            return json.load(f)
    
    @staticmethod
    def list_indexed_projects(db_dir: str = "data/db/projects") -> List[Dict[str, Any]]:
        """List all indexed projects."""
        db_path = Path(db_dir)
        if not db_path.exists():
            return []
        
        projects = []
        for project_dir in db_path.iterdir():
            if not project_dir.is_dir():
                continue
            
            metadata_file = project_dir / "metadata.json"
            if metadata_file.exists():
                with open(metadata_file, 'r') as f:
                    metadata = json.load(f)
                    projects.append(metadata)
        
        return projects
