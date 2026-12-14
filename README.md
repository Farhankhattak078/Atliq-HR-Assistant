# Atliq HR Assist 🏢🤖

### AI-Powered HR Management with Python, FastMCP & Model Context Protocol (MCP)

Atliq HR Assist is an MCP server built with **Python and FastMCP** that enables AI assistants to interact with Human Resource Management System (HRMS) operations through structured tools and prompts.

It supports employee management, leave tracking, meeting scheduling, IT support ticketing, and email notifications, providing a foundation for building intelligent, conversational HR workflows.

## ✨ Features

- 👥 **Employee Management** — Register employees with automatically generated IDs, search records using fuzzy name matching, retrieve employee profiles, and explore reporting hierarchies.
- 🏖️ **Leave Management** — Check leave balances, submit leave requests across multiple dates, and review leave history.
- 📅 **Meeting Scheduler** — Schedule, list, and cancel meetings while validating scheduling conflicts.
- 🎫 **IT Support Ticketing** — Create support tickets, update ticket statuses, and filter tickets by employee or status.
- 📧 **Email Notifications** — Send email notifications through SMTP with TLS support and attachment handling.
- 🤖 **AI-Powered Onboarding** — Provide structured onboarding prompts for MCP-compatible AI assistants.
- 🐳 **Docker Support** — Containerize the application for consistent deployment environments.
- ✅ **Structured Validation** — Use Pydantic models to validate application data.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.12+ | Core application |
| FastMCP | MCP server and tool integration |
| Pydantic v2 | Data validation |
| uv | Dependency management |
| SMTP | Email notifications |
| Docker | Containerization |

## 🏗️ Architecture

```text
                 AI Assistant / MCP Client
                           |
                           v
                    FastMCP Server
                       server.py
                           |
             +-------------+-------------+
             |             |             |
             v             v             v
         Employees       Leaves       Meetings
             |             |             |
             +-------------+-------------+
                           |
                  +--------+--------+
                  |                 |
                  v                 v
             IT Tickets        Email Service
          ticket_manager.py      emails.py
                           |
                           v
                    Pydantic Schemas
```

## 📂 Project Structure

```text
Atliq-HR-Assistant/
├── HRMS/
│   ├── __init__.py
│   ├── employee_manager.py
│   ├── leave_manager.py
│   ├── meeting_manager.py
│   ├── ticket_manager.py
│   └── schemas.py
├── emails.py
├── server.py
├── utils.py
├── Dockerfile
├── pyproject.toml
└── uv.lock
```

## 🚀 Getting Started

### Prerequisites

- Python 3.12+
- [uv](https://docs.astral.sh/uv/)
- [Docker](https://www.docker.com/) (optional)
- SMTP credentials only if you want to send email

### 1. Clone the Repository

```bash
git clone https://github.com/Farhankhattak078/Atliq-HR-Assistant.git
cd Atliq-HR-Assistant
```

### 2. Install Dependencies

```bash
uv sync
```

### 3. Configure Environment Variables

Skip this step for the local demo. To enable email, create a `.env` file in the project root with Gmail SMTP credentials:

```env
CB_EMAIL=your_email@gmail.com
CB_PASSWORD=your_gmail_app_password
```

> Never commit credentials or real employee data.

### 4. Start the Server

```bash
uv run python server.py
```

The server uses **stdio**. To try it with a local MCP client, set the executable to `uv` and pass the arguments `--directory /absolute/path/to/Atliq-HR-Assistant run python server.py`. List the available tools and try `get_employee_details` against the seeded demo records. Employee lookup does not send email.

## 🐳 Run with Docker

Build the image:

```bash
docker build -t atliq-hr-assist .
```

Run the container:

```bash
docker run --rm -it --env-file .env atliq-hr-assist
```

Ensure the Dockerfile defines the correct application entry point and transport configuration.

## 💡 Example Use Cases

An MCP-compatible AI assistant could use the server to handle requests such as:

- "Find an employee by name."
- "Check my remaining leave balance."
- "Schedule a meeting with my manager."
- "Create an IT support ticket for my laptop."
- "Send an onboarding email."

These examples illustrate intended interactions; actual capabilities depend on the tools registered by the server.

## 🔐 Production Considerations

Before deploying this project in a real HR environment, consider adding:

- Authentication and role-based access control.
- Persistent database storage.
- Employee-level authorization and data protection.
- Audit logging for sensitive HR operations.
- Automated tests and structured error handling.
- Centralized secret management and deployment monitoring.

These are recommended enhancements and are not necessarily implemented in the current version.

## 🗺️ Roadmap

- [ ] Database integration for persistent HR records.
- [ ] Role-based access control.
- [ ] Unit and integration testing.
- [ ] Structured logging and monitoring.
- [ ] Audit trails for sensitive operations.
- [ ] CI/CD pipeline.
- [ ] Integration with external calendar and HR platforms.

## 🤝 Contributing

Contributions and suggestions are welcome!

1. Fork the repository.
2. Create a feature branch.
3. Implement and test your changes.
4. Open a pull request describing your contribution.

## 📄 License

Add a `LICENSE` file to specify the license under which this project is distributed.

---

**Built with Python 🐍, FastMCP ⚡, and a passion for AI engineering.**
