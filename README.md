# AccuKnox – AI Security Engineer Trainee Assignment

**Technical Assessment Submission**

**Candidate:** Syed Umar  
**GitHub:** [TheSyedUmar](https://github.com/TheSyedUmar)  
**Role:** AI Security Engineer Trainee  
**Organization:** AccuKnox

---

## 📌 Overview

This repository contains my solutions for the AccuKnox AI Security Engineer Trainee technical assessment.

The assignment demonstrates practical knowledge of Python programming, REST API integration, database operations, data processing, visualization, and fundamental AI/LLM security concepts.

The solutions are organized into independent Python scripts, making them easy to execute, understand, and maintain.

## 📂 Repository Structure

```text
accuknox-ai-security-assignment/
│
├── README.md
├── books_to_db.py
├── student_scores.py
├── student_scores.png
├── import_users.py
├── users.csv
└── requirements.txt
```

## 🛠️ Technologies Used

| Technology | Purpose                           |
| ---------- | --------------------------------- |
| Python     | Core programming language         |
| SQLite     | Relational database management    |
| REST API   | External data retrieval           |
| Requests   | HTTP requests and API integration |
| Pandas     | Data processing (if used)         |
| Matplotlib | Data visualization                |
| CSV        | Structured data import            |
| SQL        | Database operations               |
| Ollama     | Local LLM integration concepts    |
| FastAPI    | Backend API architecture concepts |
| Qdrant     | Vector database selection         |

---

# Problem Statement 1 – Python Programming and Database Operations

## 1. API Data Retrieval and Storage

**File:** `books_to_db.py`

### Objective

Develop a Python application that retrieves book information from an external REST API, stores the retrieved information in an SQLite database, and displays the stored records.

### Implementation

- Uses the Open Library Subjects API to retrieve cybersecurity-related book information.
- Extracts book titles, authors, and publication years.
- Creates an SQLite database named `my_books.db`.
- Stores book information in a structured database table.
- Uses a unique constraint on title and author to prevent duplicate records during repeated executions.

**API Endpoint:**  
https://openlibrary.org/subjects/cybersecurity.json?limit=5

### Expected Output

```text
Book records saved successfully.

- Book Title by Author (Year)
- Book Title by Author (Year)
```

## 2. Data Processing and Visualization

**File:** `student_scores.py`

### Objective

Retrieve student test scores, calculate the average score, and represent the results using a bar chart.

### Implementation

- Retrieves student score information through an API.
- Processes student names and corresponding scores.
- Calculates the average score using Python.
- Generates a bar chart using Matplotlib.
- Displays the average score as a dashed red reference line.
- Saves the generated visualization as `student_scores.png`.

### Assumptions

Since a specific API endpoint was not provided, the script includes a sample dataset fallback when an HTTP request fails.

Expected JSON structure:

```json
[
  { "name": "Arman", "score": 84 },
  { "name": "Sara", "score": 92 },
  { "name": "John", "score": 76 }
]
```

### Output

- Average student score displayed up to two decimal places.
- Bar chart showing individual student scores.
- Dashed red line representing the average score.
- Generated image saved as `student_scores.png`.

## 3. CSV Data Import into SQLite Database

**File:** `import_users.py`

**Input File:** `users.csv`

### Objective

Read user information from a CSV file and insert the records into an SQLite database.

### Implementation

- Reads user information from `users.csv`.
- Extracts the name and email fields.
- Creates an SQLite database named `users.db`.
- Inserts records into the database using SQL queries.
- Uses parameterized SQL statements to reduce SQL injection risks.
- Normalizes email addresses using whitespace removal and lowercase conversion.
- Applies a unique constraint to email addresses to prevent duplicate entries.

### CSV Structure

```csv
name,email
Arman,arman@example.com
Sara,sara@example.com
John,john@example.com
```

### Output

- Successfully imports user records.
- Displays the stored user information.
- Prevents duplicate email entries.

---

## 4. Most Complex Python Project

**Project:** Guard Layer for an AI Agent

**GitHub Repository:** [Add Direct Project Repository URL](https://github.com/TheSyedUmar)

### Overview

This project focuses on implementing a security layer for AI agents to identify and prevent potentially malicious interactions.

The project explores security mechanisms such as:

- Prompt injection detection.
- Input validation and filtering.
- Personally Identifiable Information (PII) detection.
- Tool-call security checks.
- Allow/block decision mechanisms.
- Security event logging.

The objective is to improve the reliability and security of AI agent interactions.

## 5. Most Complex Database Project

I have primarily worked with Python-based data handling and SQLite for storing application records and logging security-related decisions.

My current database experience includes:

- Creating relational database tables.
- Performing INSERT, SELECT, and other basic SQL operations.
- Implementing unique constraints.
- Using parameterized queries.
- Managing structured application data.

I am continuously improving my knowledge of advanced SQL concepts, database optimization, and complex queries.

---

# Problem Statement 2 – AI and LLM Fundamentals

## 1. Self-Assessment

The following table represents my current understanding and practical experience.

**Rating Criteria:**

- **A:** Can work independently.
- **B:** Can work under supervision.
- **C:** Basic understanding or limited practical experience.

| Technical Area               | Self-Rating |
| ---------------------------- | ----------- |
| Large Language Models (LLMs) | B           |
| Deep Learning                | C           |
| Artificial Intelligence      | B           |
| Machine Learning             | B           |

## 2. Key Architectural Components of an LLM-Based Chatbot

An LLM-based chatbot consists of multiple components working together to process user queries and generate relevant responses.

### Architecture Workflow

```text
        User Input
             |
             v
        Frontend UI
             |
             v
       Backend API
         (FastAPI)
             |
             v
      Input Guardrails
   (Injection / PII Checks)
             |
             v
     Orchestration Layer
   (History / Instructions)
             |
             v
       RAG Pipeline
      (Optional Step)
             |
             v
       Vector Database
             |
             v
          LLM
   (Ollama / Hosted API)
             |
             v
      Output Guardrails
             |
             v
       Audit Logging
             |
             v
      Final Response
```

### Key Components

1. **Frontend:** Provides the interface through which users interact with the chatbot.
2. **Backend API:** Handles incoming requests, authentication, and rate limiting.
3. **Input Guardrails:** Detects prompt injection attempts and sensitive information such as PII.
4. **Orchestration Layer:** Manages conversation history, system instructions, and tool interactions.
5. **RAG Pipeline:** Retrieves relevant information from external knowledge sources when required.
6. **Vector Database:** Stores document embeddings and enables semantic similarity searches.
7. **LLM:** Processes the input and generates natural language responses.
8. **Output Guardrails:** Checks generated responses for sensitive information and potential security issues.
9. **Audit Logging:** Records security decisions and relevant system events for monitoring.

## 3. Vector Databases and Selection

### What is a Vector Database?

A vector database stores information as numerical representations called embeddings.

Unlike traditional databases that primarily rely on exact-value or keyword matching, vector databases support semantic similarity searches.

This allows applications to retrieve information based on meaning rather than only matching exact words.

### Recommended Vector Database: Qdrant

**Use Case:** Internal Security Runbook Assistant.

For an internal security runbook assistant containing approximately 500,000 document chunks, I would choose Qdrant.

### Reasons for Selection

- **Fast Similarity Search:** Supports efficient retrieval of semantically relevant documents.
- **Metadata Filtering:** Allows filtering based on user roles, document categories, and access permissions.
- **Scalability:** Supports large collections of vector embeddings.
- **Self-Hosting:** Can be deployed locally using Docker.
- **Security:** Supports building access-controlled retrieval workflows for internal documents.

Qdrant would be a suitable choice because it combines semantic search capabilities with metadata filtering and self-hosting options.

---

# Problem Statement 3 – Project Experience

## 1. Project I Am Most Proud Of

**Project:** Guard Layer for an AI Agent

**GitHub Repository:** [Add Direct Project Repository URL](https://github.com/TheSyedUmar)

### Project Description

The Guard Layer for an AI Agent is a security-focused project designed to protect AI applications against potentially malicious inputs and unsafe agent interactions.

It focuses on implementing security checks before and after AI model interactions.

### Key Features

- Prompt injection detection.
- Input validation and sanitization.
- PII detection.
- Tool-call validation.
- Allow/block security decisions.
- Logging and monitoring of security events.
- Integration with Ollama and FastAPI.

## 2. Why Was This Project Challenging?

1. **Prompt Injection Detection:** Developing rules that identify malicious prompts without unnecessarily blocking legitimate user requests was challenging.

2. **Security Testing:** Creating a Pytest test suite with approximately 20–30 attack prompts helped identify bypass scenarios and improve the detection logic.

3. **System Integration:** Integrating Ollama with FastAPI while maintaining consistent security decisions, PII checks, and audit logs required careful debugging and testing.

---

# ⚙️ Installation and Execution

## Prerequisites

Make sure the following are installed:

- Python 3.9 or above.
- pip (Python package manager).
- Git.

## Step 1: Clone the Repository

```bash
git clone https://github.com/TheSyedUmar/accuknox-ai-security-assignment.git
```

## Step 2: Navigate to the Project Directory

```bash
cd accuknox-ai-security-assignment
```

## Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

## Step 4: Execute the Python Scripts

Run each assignment independently:

**Problem 1 – API Data Retrieval**

```bash
python books_to_db.py
```

**Problem 2 – Data Processing and Visualization**

```bash
python student_scores.py
```

**Problem 3 – CSV to SQLite Import**

```bash
python import_users.py
```

### Generated Files

After successful execution, the following files will be generated:

| File                 | Description                             |
| -------------------- | --------------------------------------- |
| `my_books.db`        | SQLite database containing book records |
| `student_scores.png` | Student score visualization             |
| `users.db`           | SQLite database containing user records |

---

# 🔒 Security Considerations

The assignment demonstrates several basic security practices:

- Parameterized SQL queries to reduce SQL injection risks.
- Unique constraints to maintain data integrity.
- Input normalization for consistent data storage.
- Prompt injection detection concepts for AI applications.
- PII detection and security logging.
- Role-based metadata filtering considerations for RAG applications.

---

# 🎯 Conclusion

This assessment provided an opportunity to demonstrate my understanding of Python programming, API integration, database management, data visualization, and AI security fundamentals.

Through these tasks, I explored practical approaches to handling structured data, interacting with external APIs, implementing database operations, and designing security mechanisms for LLM-based applications.

I look forward to further developing my skills in AI security, machine learning, LLM application development, and secure software engineering.

---

**Submitted by:** Syed Umar  
**Role:** AI Security Engineer Trainee  
**Organization:** AccuKnox

**GitHub:** https://github.com/TheSyedUmar
