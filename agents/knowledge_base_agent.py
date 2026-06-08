"""Knowledge Base Agent"""

from typing import Dict, List, Any, Optional
from ..core.models import KnowledgeArticle, TicketCategory
from ..core.logger import setup_logger

logger = setup_logger(__name__)

class KnowledgeBaseAgent:
    """Agent for managing knowledge base and searching documentation"""
    
    def __init__(self):
        """Initialize knowledge base agent"""
        self.name = "KnowledgeBaseAgent"
        self.model = "gemini-2.0-pro"
        self.searches_performed = 0
        self.articles_retrieved = 0
        self.knowledge_base = self._initialize_knowledge_base()
        logger.info(f"Agent initialized: {self.name}")
    
    def _initialize_knowledge_base(self) -> Dict[str, List[KnowledgeArticle]]:
        """Initialize knowledge base with sample articles"""
        kb = {}
        
        # Software category articles
        kb[TicketCategory.SOFTWARE] = [
            KnowledgeArticle(
                article_id="KB-SW-001",
                title="How to Install Microsoft Office",
                content="Step-by-step guide to installing Microsoft Office suite",
                category=TicketCategory.SOFTWARE,
                keywords=['install', 'office', 'setup', 'license'],
                relevant_for=['Software Installation', 'License Issues'],
            ),
            KnowledgeArticle(
                article_id="KB-SW-002",
                title="Troubleshooting Application Crashes",
                content="Common causes and solutions for application crashes",
                category=TicketCategory.SOFTWARE,
                keywords=['crash', 'error', 'troubleshoot', 'debug'],
                relevant_for=['Software Issues', 'Error Messages'],
            ),
        ]
        
        # Hardware category articles
        kb[TicketCategory.HARDWARE] = [
            KnowledgeArticle(
                article_id="KB-HW-001",
                title="Printer Setup and Troubleshooting",
                content="Guide to setting up and troubleshooting printers",
                category=TicketCategory.HARDWARE,
                keywords=['printer', 'setup', 'paper', 'toner'],
                relevant_for=['Printer Issues', 'Hardware Setup'],
            ),
        ]
        
        # Access category articles
        kb[TicketCategory.ACCESS] = [
            KnowledgeArticle(
                article_id="KB-AC-001",
                title="User Access Management",
                content="Guide to requesting and managing user access permissions",
                category=TicketCategory.ACCESS,
                keywords=['access', 'permission', 'login', 'authentication'],
                relevant_for=['Access Issues', 'Permission Problems'],
            ),
        ]
        
        # Network category articles
        kb[TicketCategory.NETWORK] = [
            KnowledgeArticle(
                article_id="KB-NET-001",
                title="Network Troubleshooting Guide",
                content="Steps to troubleshoot common network issues",
                category=TicketCategory.NETWORK,
                keywords=['network', 'wifi', 'internet', 'connection'],
                relevant_for=['Network Issues', 'Connectivity'],
            ),
        ]
        
        # Email category articles
        kb[TicketCategory.EMAIL] = [
            KnowledgeArticle(
                article_id="KB-EM-001",
                title="Outlook Configuration and Troubleshooting",
                content="Guide to configuring and troubleshooting Outlook",
                category=TicketCategory.EMAIL,
                keywords=['outlook', 'email', 'calendar', 'meeting'],
                relevant_for=['Email Issues', 'Calendar Problems'],
            ),
        ]
        
        return kb
    
    def search_knowledge_base(
        self,
        query: str,
        category: Optional[str] = None,
        limit: int = 5
    ) -> List[Dict[str, Any]]:
        """
        Search knowledge base
        
        Args:
            query: Search query
            category: Optional category filter
            limit: Maximum results
        
        Returns:
            List of matching articles
        """
        self.searches_performed += 1
        logger.info(f"Searching knowledge base: {query}")
        
        query_lower = query.lower()
        results = []
        
        # Search in specified category or all categories
        search_categories = [TicketCategory(category)] if category else self.knowledge_base.keys()
        
        for cat in search_categories:
            articles = self.knowledge_base.get(cat, [])
            
            for article in articles:
                # Calculate relevance score
                score = self._calculate_relevance(query_lower, article)
                
                if score > 0:
                    results.append({
                        'article_id': article.article_id,
                        'title': article.title,
                        'content': article.content,
                        'category': article.category.value,
                        'keywords': article.keywords,
                        'relevance_score': score,
                    })
        
        # Sort by relevance and limit
        results.sort(key=lambda x: x['relevance_score'], reverse=True)
        results = results[:limit]
        
        self.articles_retrieved += len(results)
        logger.debug(f"Found {len(results)} relevant articles")
        
        return results
    
    def _calculate_relevance(self, query: str, article: KnowledgeArticle) -> float:
        """Calculate relevance score between query and article"""
        score = 0.0
        query_terms = query.split()
        
        # Check title match
        title_lower = article.title.lower()
        for term in query_terms:
            if term in title_lower:
                score += 0.4  # High weight for title match
        
        # Check content match
        content_lower = article.content.lower()
        for term in query_terms:
            if term in content_lower:
                score += 0.2
        
        # Check keyword match
        for term in query_terms:
            if term in [kw.lower() for kw in article.keywords]:
                score += 0.4  # High weight for keyword match
        
        # Normalize score
        return min(1.0, score)
    
    def get_article(self, article_id: str) -> Optional[Dict[str, Any]]:
        """
        Get full article by ID
        
        Args:
            article_id: Article ID
        
        Returns:
            Article data or None
        """
        logger.debug(f"Retrieving article: {article_id}")
        
        for articles in self.knowledge_base.values():
            for article in articles:
                if article.article_id == article_id:
                    return article.to_dict()
        
        logger.warning(f"Article not found: {article_id}")
        return None
    
    def get_articles_by_category(self, category: str) -> List[Dict[str, Any]]:
        """
        Get all articles in a category
        
        Args:
            category: Category name
        
        Returns:
            List of articles
        """
        try:
            cat = TicketCategory(category)
            articles = self.knowledge_base.get(cat, [])
            return [article.to_dict() for article in articles]
        except ValueError:
            logger.warning(f"Invalid category: {category}")
            return []
    
    def get_related_articles(
        self,
        article_id: str,
        limit: int = 5
    ) -> List[Dict[str, Any]]:
        """
        Get articles related to a specific article
        
        Args:
            article_id: Reference article ID
            limit: Maximum results
        
        Returns:
            List of related articles
        """
        # Find reference article
        reference_article = self.get_article(article_id)
        if not reference_article:
            return []
        
        # Search using keywords from reference article
        related = self.search_knowledge_base(
            ' '.join(reference_article['keywords']),
            limit=limit + 1  # Get one extra to exclude the reference article
        )
        
        # Remove the reference article itself
        related = [a for a in related if a['article_id'] != article_id][:limit]
        
        return related
    
    def add_article(
        self,
        title: str,
        content: str,
        category: str,
        keywords: List[str],
        relevant_for: List[str]
    ) -> Optional[KnowledgeArticle]:
        """
        Add new article to knowledge base
        
        Args:
            title: Article title
            content: Article content
            category: Category
            keywords: Keywords
            relevant_for: Relevant topics
        
        Returns:
            Created article or None
        """
        try:
            article_id = f"KB-{category[:2]}-{len(self.knowledge_base.get(TicketCategory(category), [])):03d}"
            
            article = KnowledgeArticle(
                article_id=article_id,
                title=title,
                content=content,
                category=TicketCategory(category),
                keywords=keywords,
                relevant_for=relevant_for,
            )
            
            if category not in self.knowledge_base:
                self.knowledge_base[TicketCategory(category)] = []
            
            self.knowledge_base[TicketCategory(category)].append(article)
            
            logger.info(f"Added article to knowledge base: {article_id}")
            return article
        except ValueError:
            logger.error(f"Invalid category: {category}")
            return None
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get agent statistics"""
        total_articles = sum(len(articles) for articles in self.knowledge_base.values())
        
        return {
            'agent_name': self.name,
            'model': self.model,
            'total_articles': total_articles,
            'searches_performed': self.searches_performed,
            'articles_retrieved': self.articles_retrieved,
            'average_results_per_search': (
                self.articles_retrieved / self.searches_performed
                if self.searches_performed > 0 else 0
            ),
        }
