# 🔐 LangGraph Authentication Workflow

A stateful CLI authentication system built with LangGraph. It models a login flow as a state machine — validating credentials, looping back on failure, and terminating on success or final failure.

---

## 📋 Overview

This project demonstrates how to use LangGraph's `StateGraph` to manage a multi-step, conditional workflow. A user provides credentials via the terminal; the graph validates them and routes to either a success or failure outcome.

---

## 🏗️ Architecture

```
         ┌─────────────┐
         │ input_node  │◄──────────────┐
         └──────┬──────┘               │  (wrong password)
                │                      │
                ▼                      │
  ┌─────────────────────────┐          │
  │ validate_credentials    │          │
  └────────────┬────────────┘          │
               │                       │
        (router_node)                  │
          ┌────┴─────┐                 │
          ▼           ▼                │
   ┌─────────┐  ┌──────────┐          │
   │ success │  │ failure  │──────────┘
   └────┬────┘  └────┬─────┘   (loops back to input)
        │             │
        ▼             ▼
       END           END
```

---

## ⚙️ Prerequisites

- Python 3.10+
- `langgraph`
- `langchain-core`

---

## 📦 Installation

1. **Clone the repository:**
   ```bash
   git clone <your-repo-url>
   cd authenticationWORKFLOW
   ```

2. **Install dependencies:**
   ```bash
   pip install langgraph langchain-core
   ```

   > On Windows, if `python` is not in your PATH, use the full path:
   > ```powershell
   > C:\Users\<you>\AppData\Local\Programs\Python\Python313\Scripts\pip.exe install langgraph langchain-core
   > ```

---

## 🚀 Usage

```bash
python auth.py
```

On Windows without Python in PATH:
```powershell
C:\Users\<you>\AppData\Local\Programs\Python\Python313\python.exe auth.py
```

You will be prompted to enter a password. If credentials are wrong, you will be prompted again until they match or you exit.

**Valid credentials (hardcoded for demo):**
| Field | Value |
|---|---|
| Username | `alice123` |
| Password | `123` |

---

## 🔄 Graph Nodes

| Node | Description |
|---|---|
| `input_node` | Prompts the user for a password (and username if missing) |
| `validate_credentials_node` | Checks username and password against expected values |
| `router_node` | Conditional router — sends to `success` or `failure` |
| `success_node` | Sets output to `"Login successful."` and ends |
| `failure_node` | Sets output to `"Login failed."` and ends |

---

## 🧠 State Schema

```python
class auth_state(TypedDict):
    is_authenticated: bool
    username: Optional[str]
    pwd: Optional[str]
    output: Optional[str]
```

---

## 📁 Project Structure

```
authenticationWORKFLOW/
├── auth.py       # Main script
└── README.md     # This file
```

---

## ⚠️ Notes

- Credentials are hardcoded for demonstration purposes. In production, use a database and hash passwords (e.g. with `bcrypt`).
- This project is intended as a learning example for LangGraph state machines, not a production authentication system.

---

## 📄 License

MIT — free to use and modify.
