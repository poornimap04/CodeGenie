# 🚀 CodeGenie - AI Multi-Agent Code Generator

## Overview

CodeGenie is an AI-powered multi-agent software engineering system that transforms a natural language prompt into a complete software project.

Instead of generating code in a single response, CodeGenie follows a structured software engineering workflow using multiple AI agents.

---

## Features

* 🧠 Planner Agent – Converts user requirements into a structured project plan.
* 🏗 Architect Agent – Breaks the project into implementation tasks.
* 💻 Coder Agent – Generates project files one by one.
* ✅ Validator Agent – Validates generated project files.
* 🔍 Reviewer Agent – Reviews the generated code and creates a review report.
* 🐳 Docker Generator – Automatically generates Docker deployment files.
* 📄 Automatic README generation support.
* 🎨 Generates modern HTML/CSS/JavaScript applications.

---

## Tech Stack

* Python
* LangGraph
* LangChain
* Groq LLM
* Pydantic
* Docker

---

## Project Workflow

User Prompt
↓
Planner Agent
↓
Architect Agent
↓
Coder Agent
↓
Validator Agent
↓
Reviewer Agent
↓
Docker Generator
↓
Generated Project

---

## Example Prompt

> Build a modern calculator application using HTML, CSS and JavaScript.

---

## Output

The generated project typically contains:

* index.html
* style.css
* script.js
* README.md
* Dockerfile
* docker-compose.yml
* review_report.md

---

## Future Improvements

* Self-healing agent for automatic bug fixing.
* Improved validation of generated projects.
* Support for additional frameworks.
* CI/CD integration.

---

## Author

**Poornima P**
