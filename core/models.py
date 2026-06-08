"""Data models for Autonomous IT Helpdesk System"""

from enum import Enum
from typing import Optional, List, Dict, Any
from datetime import datetime
from dataclasses import dataclass, field

class TicketStatus(str, Enum):
    """Ticket status enumeration"""
    OPEN = "open"
    IN_PROGRESS = "in_progress"
    PENDING_INFO = "pending_info"
    RESOLVED = "resolved"
    ESCALATED = "escalated"
    CLOSED = "closed"

class TicketCategory(str, Enum):
    """Ticket category enumeration"""
    SOFTWARE = "software"
    HARDWARE = "hardware"
    ACCESS = "access"
    NETWORK = "network"
    EMAIL = "email"
    OTHER = "other"

class TicketPriority(str, Enum):
    """Ticket priority enumeration"""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

@dataclass
class Ticket:
    """Ticket model"""
    ticket_id: str
    employee_id: str
    title: str
    description: str
    category: TicketCategory
    priority: TicketPriority = TicketPriority.MEDIUM
    status: TicketStatus = TicketStatus.OPEN
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)
    assigned_to: Optional[str] = None
    resolution: Optional[str] = None
    resolution_date: Optional[datetime] = None
    metadata: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert ticket to dictionary"""
        return {
            'ticket_id': self.ticket_id,
            'employee_id': self.employee_id,
            'title': self.title,
            'description': self.description,
            'category': self.category.value,
            'priority': self.priority.value,
            'status': self.status.value,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat(),
            'assigned_to': self.assigned_to,
            'resolution': self.resolution,
            'resolution_date': self.resolution_date.isoformat() if self.resolution_date else None,
            'metadata': self.metadata,
        }

@dataclass
class ClassificationResult:
    """Result of ticket classification"""
    category: TicketCategory
    priority: TicketPriority
    confidence: float
    suggested_action: str
    tags: List[str] = field(default_factory=list)

@dataclass
class TroubleshootingResult:
    """Result of troubleshooting"""
    resolved: bool
    solution: str
    steps: List[str] = field(default_factory=list)
    escalation_needed: bool = False
    escalation_reason: Optional[str] = None
    estimated_resolution_time: Optional[str] = None

@dataclass
class KnowledgeArticle:
    """Knowledge base article"""
    article_id: str
    title: str
    content: str
    category: TicketCategory
    keywords: List[str]
    relevant_for: List[str]
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'article_id': self.article_id,
            'title': self.title,
            'content': self.content,
            'category': self.category.value,
            'keywords': self.keywords,
            'relevant_for': self.relevant_for,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat(),
        }

@dataclass
class EscalationTicket:
    """Escalated ticket model"""
    escalation_id: str
    ticket_id: str
    reason: str
    escalated_to: str  # Department or person
    escalated_at: datetime = field(default_factory=datetime.now)
    priority: TicketPriority = TicketPriority.HIGH
    notes: Optional[str] = None
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'escalation_id': self.escalation_id,
            'ticket_id': self.ticket_id,
            'reason': self.reason,
            'escalated_to': self.escalated_to,
            'escalated_at': self.escalated_at.isoformat(),
            'priority': self.priority.value,
            'notes': self.notes,
        }
