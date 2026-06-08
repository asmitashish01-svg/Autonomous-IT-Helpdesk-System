# Autonomous IT Helpdesk System

## Overview

The **Autonomous IT Helpdesk System** is an AI-powered, multi-agent solution designed to automate IT support operations. It intelligently classifies support tickets, troubleshoots issues, provides knowledge base solutions, and escalates complex problems. This system integrates with multiple external systems (Jira, Confluence, Active Directory) and provides a comprehensive UI for both employees and IT teams.

## System Architecture

### Components

```
autonomous_it_helpdesk/
├── agents/                          # AI Agents
│   ├── classification_agent.py       # Ticket classification
│   ├── troubleshooting_agent.py      # Issue troubleshooting
│   ├── knowledge_base_agent.py       # Knowledge search
│   └── escalation_agent.py           # Ticket escalation
├── mcp_servers/                     # External System Integration
│   ├── jira_mcp.py                   # Jira integration
│   ├── confluence_mcp.py             # Confluence integration
│   └── active_directory_mcp.py       # AD integration
├── ui_components/                   # User Interface Components
│   ├── support_portal.py             # Employee portal
│   ├── chatbot_interface.py          # AI chatbot
│   ├── ticket_dashboard.py           # Admin dashboard
│   └── knowledge_search_portal.py    # Knowledge portal
├── core/                            # Core Utilities
│   ├── config.py                     # Configuration management
│   ├── logger.py                     # Logging setup
│   ├── models.py                     # Data models
│   ├── ticket_manager.py             # Ticket lifecycle management
│   └── agent_coordinator.py          # Agent-to-Agent communication
├── data/                            # Data and samples
│   └── sample_data.py                # Demo data
├── tests/                           # Test suite
│   └── test_system.py                # Unit tests
├── app.py                           # Flask application
├── requirements.txt                 # Python dependencies
├── config.yaml                      # Configuration file
└── README.md                        # This file
```

## Google ADK Agents

### 1. **Ticket Classification Agent**
**Purpose:** Automatically classify incoming support tickets

**Capabilities:**
- Analyzes ticket title and description
- Determines issue category (Software, Hardware, Access, Network, Email)
- Assigns priority level (Critical, High, Medium, Low)
- Calculates confidence score
- Suggests routing and action

**Features:**
- Keyword-based classification
- Confidence scoring (50-95%)
- Automatic tag extraction
- Priority assessment

### 2. **Troubleshooting Agent**
**Purpose:** Provide automated solutions for common issues

**Capabilities:**
- Matches issues against troubleshooting database
- Provides step-by-step solutions
- Suggests temporary workarounds
- Determines escalation necessity
- Estimates resolution time

**Database includes:**
- Software installation and crash recovery
- Hardware connectivity issues
- Access and authentication problems
- Network connectivity troubleshooting
- Email configuration

### 3. **Knowledge Base Agent**
**Purpose:** Search and manage knowledge articles

**Capabilities:**
- Indexes and searches knowledge base
- Ranks results by relevance
- Retrieves full articles
- Manages article ratings
- Provides related article suggestions
- Supports category-based browsing

**Features:**
- Full-text search
- Relevance scoring
- Article management (CRUD)
- Category organization
- Related article suggestions

### 4. **Escalation Agent**
**Purpose:** Handle complex tickets requiring human intervention

**Capabilities:**
- Evaluates escalation criteria
- Routes to appropriate department
- Manages escalation queue
- Tracks escalation status
- Handles SLA monitoring
- Updates escalation notes

**Routing:**
- Software issues → Software Support Department
- Hardware issues → Hardware Support Department
- Access issues → Access Management Team
- Network issues → Network Operations Center
- Email issues → Email Support Team

## MCP (Model Context Protocol) Servers

### 1. **Jira MCP**
**Integration with Jira for ticket management**

**Functions:**
- `create_issue()` - Create tickets in Jira
- `get_issue()` - Retrieve issue details
- `update_issue()` - Update ticket fields
- `search_issues()` - Query issues using JQL
- `transition_issue()` - Change issue status
- `add_comment()` - Add notes to issues

**Configuration:**
```yaml
jira:
  url: https://your-jira-instance.atlassian.net
  api_token: ${JIRA_TOKEN}
  email: ${JIRA_EMAIL}
```

### 2. **Confluence MCP**
**Integration with Confluence for knowledge management**

**Functions:**
- `search_pages()` - Search documentation
- `get_page()` - Retrieve knowledge articles
- `create_page()` - Add new documentation
- `update_page()` - Edit knowledge articles
- `get_page_by_title()` - Find pages by title
- `get_child_pages()` - Get page hierarchy

**Configuration:**
```yaml
confluence:
  url: https://your-confluence-instance.atlassian.net
  api_token: ${CONFLUENCE_TOKEN}
  email: ${CONFLUENCE_EMAIL}
```

### 3. **Active Directory MCP**
**Integration with Active Directory for user management**

**Functions:**
- `get_user()` - Retrieve user information
- `search_users()` - Search user directory
- `get_department_users()` - Get users by department
- `get_user_groups()` - List user group memberships
- `add_user_to_group()` - Grant group access
- `remove_user_from_group()` - Revoke group access
- `check_access()` - Verify resource access
- `enable_user()` / `disable_user()` - Manage accounts

**Configuration:**
```yaml
active_directory:
  server: your-ad-server.domain.com
  domain: your-domain.com
  username: ${AD_USERNAME}
  password: ${AD_PASSWORD}
```

## Agent-to-Agent (A2A) Communication

### Communication Flow

```
1. Employee submits ticket
   ↓
2. Classification Agent classifies issue
   ↓
3. Troubleshooting Agent provides solution
   ↓
4. Knowledge Base Agent searches documentation
   ↓
5. If unresolved → Escalation Agent escalates
   ↓
6. Ticket resolved or escalated to human
```

### Message Broker

The **AgentCoordinator** manages A2A communication:

```python
# Example: Agent-to-Agent message
coordinator.send_message(
    sender=AgentType.CLASSIFICATION,
    receiver=AgentType.TROUBLESHOOTING,
    action="troubleshoot",
    payload={'ticket_id': 'TKT-001', 'category': 'software'}
)
```

## UI Components

### 1. **Employee Support Portal**
**Self-service portal for ticket management**

**Features:**
- Submit new support tickets
- View ticket status
- Track ticket progress
- Add attachments
- View resolution
- Rate resolution quality

**Pages:**
- Home/Dashboard
- Submit Ticket Form
- My Tickets List
- Ticket Detail View
- Search

### 2. **Chatbot Interface**
**AI-powered conversational support**

**Features:**
- Natural language understanding
- Intent recognition
- Guided ticket submission
- Knowledge base search
- Ticket status lookup
- Feedback and ratings

**Conversation Management:**
- Session tracking
- Conversation history
- Quality ratings
- Intent-based responses

### 3. **Ticket Dashboard**
**Administrative dashboard for IT teams**

**Widgets:**
- Ticket statistics (total, open, in-progress, resolved)
- Active ticket queue
- Category breakdown charts
- Priority distribution
- SLA status monitoring
- Recent activity feed

**Features:**
- Real-time metrics
- Filtering and sorting
- Export capabilities
- Analytics views
- Escalation queue

### 4. **Knowledge Search Portal**
**Centralized knowledge base access**

**Features:**
- Full-text search
- Category browsing
- Featured articles
- Article ratings
- Related articles
- Recent searches

**Search Capabilities:**
- Keyword search
- Category filtering
- Relevance ranking
- Article recommendations

## Data Models

### Ticket
```python
@dataclass
class Ticket:
    ticket_id: str
    employee_id: str
    title: str
    description: str
    category: TicketCategory
    priority: TicketPriority
    status: TicketStatus
    created_at: datetime
    updated_at: datetime
    assigned_to: Optional[str]
    resolution: Optional[str]
    metadata: Dict[str, Any]
```

### Classification Result
```python
@dataclass
class ClassificationResult:
    category: TicketCategory
    priority: TicketPriority
    confidence: float
    suggested_action: str
    tags: List[str]
```

### Troubleshooting Result
```python
@dataclass
class TroubleshootingResult:
    resolved: bool
    solution: str
    steps: List[str]
    escalation_needed: bool
    escalation_reason: Optional[str]
```

## API Endpoints

### Ticket Management
```
POST   /api/tickets                    # Create ticket
GET    /api/tickets/<id>               # Get ticket
PUT    /api/tickets/<id>               # Update ticket
GET    /api/tickets/employee/<emp_id>  # Get employee tickets
GET    /api/tickets                    # List all tickets
```

### Agent Operations
```
POST   /api/agents/classify            # Classify ticket
POST   /api/agents/troubleshoot        # Get troubleshooting steps
POST   /api/agents/escalate            # Escalate ticket
```

### Knowledge Base
```
GET    /api/knowledge/search           # Search knowledge base
GET    /api/knowledge/articles/<id>    # Get article
```

### System
```
GET    /api/dashboard                  # Get dashboard data
GET    /health                         # Health check
GET    /status                         # System status
POST   /api/chatbot/start              # Start chat session
POST   /api/chatbot/message            # Send message
```

## Installation & Setup

### 1. Prerequisites
- Python 3.8+
- pip (Python package manager)
- Git

### 2. Clone Repository
```bash
cd autonomous_it_helpdesk
```

### 3. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Configuration
```bash
# Copy environment template
cp .env.example .env

# Edit .env with your credentials
# Add your API keys for:
# - Google AI SDK
# - Jira
# - Confluence
# - Active Directory
```

### 6. Update config.yaml
```yaml
# Set your MCP server URLs and credentials
# Configure AI model settings
# Set logging preferences
```

### 7. Run Application
```bash
# Start Flask server
python app.py

# Server will be available at http://localhost:5000
```

## Usage Examples

### Create a Support Ticket
```bash
curl -X POST http://localhost:5000/api/tickets \
  -H "Content-Type: application/json" \
  -d '{
    "employee_id": "EMP001",
    "title": "Cannot connect to VPN",
    "description": "VPN shows connection error",
    "category": "network"
  }'
```

### Search Knowledge Base
```bash
curl http://localhost:5000/api/knowledge/search?q=printer+setup
```

### Start Chatbot Session
```bash
curl -X POST http://localhost:5000/api/chatbot/start \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": "EMP001",
    "session_id": "sess_12345"
  }'
```

### Get Dashboard
```bash
curl http://localhost:5000/api/dashboard
```

## Running Tests

```bash
# Run all tests
python -m pytest tests/

# Run specific test file
python -m pytest tests/test_system.py

# Run with coverage
python -m pytest --cov=. tests/
```

## Running Demo

```bash
python data/sample_data.py
```

This will:
- Create sample tickets
- Demonstrate classification
- Show troubleshooting
- Display knowledge base search
- Show escalation workflow

## System Status Monitoring

### Health Check
```bash
curl http://localhost:5000/health
```

### System Status
```bash
curl http://localhost:5000/status
```

Returns:
- Agent status (active/inactive)
- MCP server connectivity
- System health indicators

## Logging

Logs are written to:
- Console output (INFO level)
- `logs/helpdesk_YYYYMMDD.log` (daily rotation)

Configure logging in `config.yaml`:
```yaml
logging:
  level: INFO
  format: "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
  file: logs/helpdesk.log
```

## Performance Metrics

The system tracks:
- Ticket classification accuracy
- Troubleshooting resolution rate
- Average response time
- Escalation rate
- Agent performance statistics
- Knowledge base usage
- Chatbot satisfaction

## Security Considerations

1. **API Authentication:** Implement JWT token authentication
2. **Credential Management:** Use environment variables for sensitive data
3. **Database Security:** Encrypt sensitive ticket information
4. **Access Control:** Role-based access to dashboard and portals
5. **Audit Logging:** Track all actions for compliance

## Troubleshooting

### Issue: Agents not responding
- Check agent registration in AgentCoordinator
- Verify handlers are registered for actions
- Check logs for error messages

### Issue: MCP servers not connecting
- Verify credentials in .env file
- Check URL configuration in config.yaml
- Test connectivity to external services

### Issue: Tickets not being classified
- Ensure classification agent is initialized
- Check that ticket data is valid
- Review classification logic for edge cases

## Future Enhancements

1. **Machine Learning:** Improve classification accuracy with ML models
2. **Real-time Notifications:** WebSocket support for live updates
3. **Advanced Analytics:** Predictive analysis for ticket trends
4. **Multi-language Support:** Multilingual ticket processing
5. **Mobile App:** Native mobile application
6. **Sentiment Analysis:** Detect frustration in ticket descriptions
7. **Auto-categorization:** Deep learning for better categorization
8. **Integration:** Additional system integrations (ServiceNow, etc.)

## Contributing

Contributions welcome! Please:
1. Fork the repository
2. Create feature branch
3. Commit changes
4. Push to branch
5. Create Pull Request

## License

Proprietary - HCLTech

## Support

For issues and questions:
- Email: support@hcltech.com
- Documentation: [Link to wiki]
- Issue Tracker: [Link to tracker]

## Version

**v1.0.0** - June 2026

---

**Last Updated:** June 8, 2026
**Author:** Autonomous IT Helpdesk Team
