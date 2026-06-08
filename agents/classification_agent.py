"""Ticket Classification Agent"""

from typing import Dict, Any, Optional
from ..core.models import Ticket, TicketCategory, TicketPriority, ClassificationResult
from ..core.logger import setup_logger

logger = setup_logger(__name__)

class TicketClassificationAgent:
    """Agent for classifying support tickets"""
    
    def __init__(self):
        """Initialize ticket classification agent"""
        self.name = "TicketClassificationAgent"
        self.model = "gemini-2.0-pro"
        self.classifications_made = 0
        logger.info(f"Agent initialized: {self.name}")
    
    def classify_ticket(
        self,
        title: str,
        description: str,
        employee_info: Optional[Dict[str, Any]] = None
    ) -> ClassificationResult:
        """
        Classify a support ticket
        
        Args:
            title: Ticket title
            description: Ticket description
            employee_info: Optional employee information
        
        Returns:
            Classification result
        """
        logger.info(f"Classifying ticket: {title}")
        
        # Analyze ticket content
        analysis = self._analyze_content(title, description)
        
        # Determine category
        category = self._determine_category(analysis)
        
        # Determine priority
        priority = self._determine_priority(analysis, description)
        
        # Generate suggested action
        suggested_action = self._generate_action(category, priority)
        
        # Extract tags
        tags = self._extract_tags(analysis)
        
        # Calculate confidence
        confidence = self._calculate_confidence(analysis)
        
        self.classifications_made += 1
        
        result = ClassificationResult(
            category=category,
            priority=priority,
            confidence=confidence,
            suggested_action=suggested_action,
            tags=tags
        )
        
        logger.debug(f"Classification result: {category.value}, {priority.value}, "
                    f"confidence: {confidence:.2%}")
        
        return result
    
    def _analyze_content(self, title: str, description: str) -> Dict[str, Any]:
        """Analyze ticket content for classification clues"""
        content = f"{title} {description}".lower()
        
        analysis = {
            'has_software_keywords': any(
                kw in content for kw in ['software', 'application', 'app', 'install', 
                                         'crash', 'error', 'bug', 'license', 'update']
            ),
            'has_hardware_keywords': any(
                kw in content for kw in ['printer', 'monitor', 'keyboard', 'mouse', 
                                         'hardware', 'device', 'laptop', 'desktop', 'broken']
            ),
            'has_access_keywords': any(
                kw in content for kw in ['access', 'permission', 'login', 'password', 
                                         'authenticate', 'locked', 'unlock', 'grant']
            ),
            'has_network_keywords': any(
                kw in content for kw in ['network', 'wifi', 'internet', 'vpn', 'connection', 
                                         'offline', 'speed', 'bandwidth']
            ),
            'has_email_keywords': any(
                kw in content for kw in ['email', 'outlook', 'mail', 'calendar', 
                                         'meeting', 'send', 'receive']
            ),
            'has_urgent_keywords': any(
                kw in content for kw in ['urgent', 'critical', 'down', 'broken', 'blocked', 
                                         'cannot work', 'stop']
            ),
            'has_blocking_keywords': any(
                kw in content for kw in ['blocking', 'blocked', 'cannot', 'unable', 'prevent']
            ),
            'content_length': len(description),
        }
        
        return analysis
    
    def _determine_category(self, analysis: Dict[str, Any]) -> TicketCategory:
        """Determine ticket category based on analysis"""
        if analysis['has_software_keywords']:
            return TicketCategory.SOFTWARE
        elif analysis['has_hardware_keywords']:
            return TicketCategory.HARDWARE
        elif analysis['has_access_keywords']:
            return TicketCategory.ACCESS
        elif analysis['has_network_keywords']:
            return TicketCategory.NETWORK
        elif analysis['has_email_keywords']:
            return TicketCategory.EMAIL
        else:
            return TicketCategory.OTHER
    
    def _determine_priority(self, analysis: Dict[str, Any], description: str) -> TicketPriority:
        """Determine ticket priority based on analysis"""
        if analysis['has_urgent_keywords'] and analysis['has_blocking_keywords']:
            return TicketPriority.CRITICAL
        elif analysis['has_urgent_keywords'] or analysis['has_blocking_keywords']:
            return TicketPriority.HIGH
        elif analysis['content_length'] > 500:  # More detailed = potentially important
            return TicketPriority.MEDIUM
        else:
            return TicketPriority.LOW
    
    def _generate_action(self, category: TicketCategory, priority: TicketPriority) -> str:
        """Generate suggested action based on classification"""
        actions = {
            (TicketCategory.SOFTWARE, TicketPriority.CRITICAL): "Immediately forward to Senior Support",
            (TicketCategory.SOFTWARE, TicketPriority.HIGH): "Forward to Software Support Team",
            (TicketCategory.HARDWARE, TicketPriority.CRITICAL): "Contact IT Hardware Team - Urgent",
            (TicketCategory.HARDWARE, TicketPriority.HIGH): "Schedule hardware repair/replacement",
            (TicketCategory.ACCESS, TicketPriority.CRITICAL): "Grant emergency access immediately",
            (TicketCategory.ACCESS, TicketPriority.HIGH): "Process access request expedited",
            (TicketCategory.NETWORK, TicketPriority.HIGH): "Check network connectivity",
            (TicketCategory.EMAIL, TicketPriority.HIGH): "Escalate to Email Team",
        }
        
        default_action = f"Route to {category.value.title()} Support Team"
        return actions.get((category, priority), default_action)
    
    def _extract_tags(self, analysis: Dict[str, Any]) -> list:
        """Extract relevant tags from analysis"""
        tags = []
        
        if analysis['has_software_keywords']:
            tags.append('software')
        if analysis['has_hardware_keywords']:
            tags.append('hardware')
        if analysis['has_access_keywords']:
            tags.append('access')
        if analysis['has_network_keywords']:
            tags.append('network')
        if analysis['has_email_keywords']:
            tags.append('email')
        if analysis['has_urgent_keywords']:
            tags.append('urgent')
        if analysis['has_blocking_keywords']:
            tags.append('blocking')
        
        return tags
    
    def _calculate_confidence(self, analysis: Dict[str, Any]) -> float:
        """Calculate confidence score of classification"""
        # Base confidence
        confidence = 0.6
        
        # Increase if multiple keywords match
        matching_categories = sum([
            analysis['has_software_keywords'],
            analysis['has_hardware_keywords'],
            analysis['has_access_keywords'],
            analysis['has_network_keywords'],
            analysis['has_email_keywords'],
        ])
        
        if matching_categories == 1:
            confidence = 0.95  # High confidence with single clear category
        elif matching_categories > 1:
            confidence = 0.70  # Lower confidence with multiple matches
        
        # Adjust based on content quality
        if analysis['content_length'] > 100:
            confidence = min(0.95, confidence + 0.10)
        
        return min(1.0, max(0.5, confidence))  # Clamp between 0.5 and 1.0
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get agent statistics"""
        return {
            'agent_name': self.name,
            'model': self.model,
            'classifications_made': self.classifications_made,
        }
