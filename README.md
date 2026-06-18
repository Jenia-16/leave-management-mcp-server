##Project Overview: 

This project demonstrates a Model Context Protocol (MCP) server built using Python and FastMCP.

The server integrates with Claude Desktop and allows employees to:
- Check leave balances
- View leave history
- Apply for leave
- Retrieve employee details

Employee data is stored in JSON.

##Architecture:

Claude Desktop
       ↓
MCP Server(Python/FastMCP)
       ↓
employees.json


##Example Queries:

1) How many leave days does Alice have?

2) Apply leave for E002 on 2026-07-10.

3) Show employee details for Diana Wilson.

