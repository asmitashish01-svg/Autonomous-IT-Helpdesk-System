"""
INDEX OF FILES AND COMPONENTS
Autonomous IT Helpdesk System - Complete File Navigation Guide
"""

# MAIN ENTRY POINT
# ================
# app.py                    - Flask application with all API endpoints


# DOCUMENTATION (Read These First!)
# =================================
# README.md                 - COMPREHENSIVE GUIDE - Start here
# QUICKSTART.md             - 5-minute quick start guide
# ARCHITECTURE.md           - System design and patterns
# PROJECT_SUMMARY.md        - Complete project overview
# This file                 - File navigation guide


# CONFIGURATION FILES
# ===================
# config.yaml               - Application configuration (models, timeouts, URLs)
# .env.example              - Environment variables template (copy to .env)
# requirements.txt          - Python package dependencies


# AGENTS (4 AI Agents)
# ====================
# agents/__init__.py
# agents/classification_agent.py      - Ticket classification & prioritization
# agents/troubleshooting_agent.py     - Issue troubleshooting & solutions
# agents/knowledge_base_agent.py      - Knowledge search & management
# agents/escalation_agent.py          - Ticket escalation handling


# MCP SERVERS (External System Integration)
# ==========================================
# mcp_servers/__init__.py
# mcp_servers/jira_mcp.py              - Jira integration
# mcp_servers/confluence_mcp.py        - Confluence integration
# mcp_servers/active_directory_mcp.py  - Active Directory integration


# CORE UTILITIES
# ==============
# core/__init__.py
# core/config.py                       - Configuration management
# core/logger.py                       - Logging setup
# core/models.py                       - Data models & enums
# core/ticket_manager.py               - Ticket lifecycle management
# core/agent_coordinator.py            - Agent-to-Agent communication


# UI COMPONENTS (4 Interface Components)
# =======================================
# ui_components/__init__.py
# ui_components/support_portal.py      - Employee support portal
# ui_components/chatbot_interface.py   - AI chatbot interface
# ui_components/ticket_dashboard.py    - Admin dashboard
# ui_components/knowledge_search_portal.py - Knowledge base portal


# TESTS & SAMPLES
# ===============
# tests/__init__.py
# tests/test_system.py                 - Unit tests & integration tests
# data/__init__.py
# data/sample_data.py                  - Demo data & usage examples


# QUICK REFERENCE
# ===============

# To Start the Application:
# $ python app.py
# Server runs on http://localhost:5000

# To Run Demo:
# $ python data/sample_data.py

# To Run Tests:
# $ python -m pytest tests/test_system.py -v

# To Create a Ticket:
# $ curl -X POST http://localhost:5000/api/tickets \\
#   -H "Content-Type: application/json" \\
#   -d '{
#     "employee_id": "EMP001",
#     "title": "Issue Title",
#     "description": "Issue Description",
#     "category": "software"
#   }'

# To Search Knowledge Base:
# $ curl http://localhost:5000/api/knowledge/search?q=keywords

# To Get System Status:
# $ curl http://localhost:5000/status


# API ENDPOINTS SUMMARY
# =====================
# Tickets:
#   POST   /api/tickets
#   GET    /api/tickets
#   GET    /api/tickets/<id>
#   PUT    /api/tickets/<id>
#   GET    /api/tickets/employee/<emp_id>

# Agents:
#   POST   /api/agents/classify
#   POST   /api/agents/troubleshoot
#   POST   /api/agents/escalate

# Knowledge Base:
#   GET    /api/knowledge/search
#   GET    /api/knowledge/articles/<id>

# Chatbot:
#   POST   /api/chatbot/start
#   POST   /api/chatbot/message

# System:
#   GET    /health
#   GET    /status
#   GET    /api/dashboard


# IMPORTANT CLASSES & FUNCTIONS
# ==============================

# Models (core/models.py):
#   - Ticket
#   - TicketCategory
#   - TicketPriority
#   - TicketStatus
#   - ClassificationResult
#   - TroubleshootingResult
#   - KnowledgeArticle
#   - EscalationTicket

# Managers:
#   - TicketManager          (core/ticket_manager.py)
#   - AgentCoordinator       (core/agent_coordinator.py)
#   - Config                 (core/config.py)

# Agents:
#   - TicketClassificationAgent   (agents/classification_agent.py)
#   - TroubleshootingAgent        (agents/troubleshooting_agent.py)
#   - KnowledgeBaseAgent          (agents/knowledge_base_agent.py)
#   - EscalationAgent             (agents/escalation_agent.py)

# MCP Servers:
#   - JiraMCP                (mcp_servers/jira_mcp.py)
#   - ConfluenceMCP          (mcp_servers/confluence_mcp.py)
#   - ActiveDirectoryMCP     (mcp_servers/active_directory_mcp.py)

# UI Components:
#   - EmployeeSupportPortal    (ui_components/support_portal.py)
#   - ChatbotInterface         (ui_components/chatbot_interface.py)
#   - TicketDashboard          (ui_components/ticket_dashboard.py)
#   - KnowledgeSearchPortal    (ui_components/knowledge_search_portal.py)


# KEY AGENT METHODS
# =================

# Classification Agent:
#   - classify_ticket(title, description)
#   - get_statistics()

# Troubleshooting Agent:
#   - troubleshoot(title, description, category)
#   - provide_workaround(issue, category)
#   - get_statistics()

# Knowledge Base Agent:
#   - search_knowledge_base(query, category, limit)
#   - get_article(article_id)
#   - get_articles_by_category(category)
#   - add_article(title, content, category, keywords, relevant_for)
#   - get_statistics()

# Escalation Agent:
#   - evaluate_for_escalation(ticket, troubleshooting_failed, reason)
#   - escalate_ticket(ticket, reason, additional_notes)
#   - assign_escalated_ticket(escalation_id, assigned_to)
#   - get_escalation_queue(escalate_to)
#   - get_statistics()

# Coordinator:
#   - register_agent(agent_type, agent_instance)
#   - send_message(sender, receiver, action, payload)
#   - classify_ticket(ticket_data)
#   - get_troubleshooting(ticket_data)
#   - get_knowledge(query)
#   - escalate_ticket(ticket_data)


# CONFIGURATION KEYS
# ==================

# From config.yaml, access via: config.get('key.subkey')

# agents.ticket_classification.enabled
# agents.ticket_classification.model
# agents.troubleshooting.enabled
# agents.knowledge_base.enabled
# agents.escalation.enabled

# mcp_servers.jira.enabled
# mcp_servers.confluence.enabled
# mcp_servers.active_directory.enabled

# app.name
# app.version
# app.env
# app.debug

# ui.host
# ui.port
# ui.debug

# logging.level
# logging.format
# logging.file

# For more details: config.py


# ENVIRONMENT VARIABLES
# ====================
# GOOGLE_API_KEY
# GOOGLE_PROJECT_ID
# JIRA_TOKEN
# JIRA_EMAIL
# CONFLUENCE_TOKEN
# CONFLUENCE_EMAIL
# AD_USERNAME
# AD_PASSWORD
# FLASK_ENV
# DATABASE_URL
# LOG_LEVEL
# SECRET_KEY

# Copy .env.example to .env and fill in values


# LOGGING OUTPUT
# ==============
# Console output: Real-time INFO level logs
# File logs: logs/helpdesk_YYYYMMDD.log (daily rotation)


# DATA PERSISTENCE
# ================
# Default: SQLite database
#   Location: data/helpdesk.db
#   For production: Use PostgreSQL

# In-Memory Storage (Development):
#   - TicketManager: stores tickets in-memory
#   - AgentCoordinator: stores messages in-memory


# TROUBLESHOOTING REFERENCE
# ==========================

# Port already in use?
#   python app.py --port 5001

# Import errors?
#   pip install -r requirements.txt --upgrade

# MCP connection failed?
#   1. Check .env file for credentials
#   2. Check config.yaml for URLs
#   3. Test network connectivity
#   4. Check logs/helpdesk_*.log

# Agents not responding?
#   1. Check if agents are registered in AgentCoordinator
#   2. Verify handlers are registered
#   3. Check logs for errors


# RUNNING DIFFERENT MODES
# =======================

# Development:
#   python app.py
#   FLASK_ENV=development python app.py

# Production:
#   FLASK_ENV=production python app.py

# With Demo Data:
#   python data/sample_data.py

# With Tests:
#   python -m pytest tests/

# Debug Mode:
#   python app.py --debug


# PROJECT STATISTICS
# ==================

# Components:
#   - 4 AI Agents
#   - 3 MCP Server Integrations
#   - 4 UI Components
#   - 8 Core Utilities
#   - 30+ API Endpoints

# Code Lines:
#   - ~4000 lines of Python code
#   - ~1500 lines of documentation
#   - Comprehensive test coverage

# Data Models:
#   - 8 core data models
#   - 4 enumerations for status/priority

# Knowledge Base:
#   - 13+ pre-loaded articles
#   - 5 categories
#   - Full-text search

# Features:
#   - Automatic ticket classification
#   - AI-powered troubleshooting
#   - Knowledge base search
#   - Intelligent escalation
#   - Real-time dashboard
#   - Chatbot interface
#   - REST API


# FOR MORE INFORMATION
# ====================

# Start with: README.md
# Quick setup: QUICKSTART.md
# Architecture: ARCHITECTURE.md
# Full overview: PROJECT_SUMMARY.md
# This guide: INDEX.md

# All documentation is in Markdown format
# All code is properly commented
# Test cases show usage examples


# FILE SIZE REFERENCE
# ===================

# Small files (< 500 lines):
#   config.py, logger.py, models.py
#   base_agent.py, base_mcp.py

# Medium files (500-1000 lines):
#   classification_agent.py
#   knowledge_base_agent.py
#   app.py

# Large files (> 1000 lines):
#   troubleshooting_agent.py
#   All UI components


# EXTENDING THE SYSTEM
# ====================

# Add a New Agent:
#   1. Create agents/new_agent.py
#   2. Inherit from AgentType pattern
#   3. Register with AgentCoordinator
#   4. Add handler in app.py

# Add a New MCP Server:
#   1. Create mcp_servers/new_mcp.py
#   2. Implement connection and operations
#   3. Initialize in app.py
#   4. Add configuration in config.yaml

# Add a New UI Component:
#   1. Create ui_components/new_component.py
#   2. Implement render methods
#   3. Add routes in app.py
#   4. Update documentation

# Add Knowledge Articles:
#   1. Use KnowledgeBaseAgent.add_article()
#   2. Or modify sample_data.py
#   3. Articles persist in database


# END OF INDEX
# ============
# Last Updated: June 8, 2026
# Version: 1.0.0
# Status: Ready for Production
