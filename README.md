<p align="center">
  <img src="https://internship.flyrank.ai/assets/flyrank-wordmark-onDark.svg" alt="FlyRank AI Banner" width="100%" />
</p>

# FlyRank AI - Backend Engineering Internship

> Backend engineering internship at FlyRank AI — building scalable APIs and backend systems.

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115%2B-009688)](https://fastapi.tiangolo.com)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

---

## Table of Contents

- [Project Overview](#project-overview)
- [Tech Stack](#tech-stack)
- [Repository Structure](#repository-structure)
- [Getting Started](#getting-started)
- [API Reference](#api-reference)
- [Diagrams](#diagrams)
- [Contributing](#contributing)
- [License](#license)

---

## Project Overview

This repository contains the work completed during the **FlyRank AI Backend Engineering Internship**. The program focuses on designing, building, and documenting production-ready backend services using modern Python frameworks and industry best practices.

```mermaid
graph LR
    A[Client] --> B[FastAPI Server]
    B --> C[Routes / Handlers]
    C --> D[JSON Response]
    style A fill:#e1f5fe,stroke:#0288d1
    style B fill:#e8f5e9,stroke:#388e3c
    style D fill:#fff3e0,stroke:#f57c00
```

---

## Tech Stack

| Technology  | Purpose                |
| ----------- | ---------------------- |
| **Python**  | Programming Language   |
| **FastAPI** | Web Framework          |
| **Uvicorn** | ASGI Server            |
| **Git**     | Version Control        |

---

## Repository Structure

```text
flyrank-ai-backend-engineering/
│
├── Week 1/
│   └── week1.py          # Basic FastAPI application
│
├── .gitignore
├── README.md
└── LICENSE
```

---

## Getting Started

### Prerequisites

- Python 3.10+
- pip (Python package manager)

### Installation

```bash
# Clone the repository
git clone https://github.com/ZainulabdeenOfficial/flyrank-ai-backend-engineering.git
cd flyrank-ai-backend-engineering

# Install dependencies
pip install fastapi uvicorn
```

### Run the Server

```bash
uvicorn Week1.week1:app --reload
```

Server starts at **http://127.0.0.1:8000**.

Interactive API docs at **http://127.0.0.1:8000/docs**.

---

## API Reference

### `GET /`

Returns a greeting message.

**Response:**

```json
{
  "message": "Hello FlyRank"
}
```

### `GET /name`

Returns the developer's name.

**Response:**

```json
{
  "name": "M Zain Ul Abideen"
}
```

---

## Diagrams

### Application Architecture

```mermaid
flowchart TD
    subgraph Client
        B[Browser / cURL / Postman]
    end

    subgraph Server
        F[FastAPI App]
        R1["GET /"]
        R2["GET /name"]
    end

    B -->|HTTP Request| F
    F --> R1
    F --> R2
    R1 -->|JSON| B
    R2 -->|JSON| B
```

### Request/Response Flow

```mermaid
sequenceDiagram
    participant C as Client
    participant S as FastAPI Server
    participant H as Route Handler

    C->>S: GET /
    S->>H: route handler
    H-->>S: {"message": "Hello FlyRank"}
    S-->>C: 200 OK (JSON)

    C->>S: GET /name
    S->>H: route handler
    H-->>S: {"name": "M Zain Ul Abideen"}
    S-->>C: 200 OK (JSON)
```

---

## Contributing

This is a personal internship repository. Contributions are not expected, but feel free to fork and experiment.

---

## License

Distributed under the MIT License. See `LICENSE` for more information.

---

<p align="center">
  Built with ❤️ during the FlyRank AI Backend Engineering Internship
</p>
