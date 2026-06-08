# Quick Start Guide

## Get Started in 5 Minutes

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Setup Environment
```bash
cp .env.example .env
# Edit .env with your API keys
```

### Step 3: Run Application
```bash
python app.py
```

### Step 4: Access UI
- Employee Portal: `http://localhost:5000/portal`
- Dashboard: `http://localhost:5000/dashboard`
- Knowledge Base: `http://localhost:5000/knowledge`

### Step 5: Create Test Ticket
```bash
curl -X POST http://localhost:5000/api/tickets \
  -H "Content-Type: application/json" \
  -d '{
    "employee_id": "EMP001",
    "title": "Test Issue",
    "description": "This is a test",
    "category": "software"
  }'
```

## Demo

Run the demo to see system in action:
```bash
python data/sample_data.py
```

## API Testing

Use the included endpoints:

```bash
# List all tickets
curl http://localhost:5000/api/tickets

# Search knowledge base
curl http://localhost:5000/api/knowledge/search?q=software

# Get system status
curl http://localhost:5000/status

# Start chatbot
curl -X POST http://localhost:5000/api/chatbot/start \
  -H "Content-Type: application/json" \
  -d '{"user_id":"EMP001","session_id":"sess1"}'
```

## Run Tests

```bash
python -m pytest tests/test_system.py -v
```

## Next Steps

1. Configure MCP servers (Jira, Confluence, Active Directory)
2. Customize agent models and parameters
3. Add more knowledge base articles
4. Deploy to production
5. Monitor system metrics

## Need Help?

- Check `README.md` for comprehensive documentation
- Review `config.yaml` for configuration options
- Check logs in `logs/` directory
- Review test cases in `tests/`

## Common Issues

**Port already in use?**
```bash
python app.py --port 5001
```

**Import errors?**
```bash
pip install -r requirements.txt --upgrade
```

**MCP connection failed?**
- Check credentials in `.env`
- Verify URLs in `config.yaml`
- Ensure VPN/network access

---

Happy troubleshooting! 🚀
