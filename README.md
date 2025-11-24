# Task Planning System with Human-in-the-Loop

A customizable task planning system that generates step-by-step plans for complex tasks. It features a **Human-in-the-Loop** workflow, allowing for review, approval, and real-time modification before plans are finalized.

## Features

* 🤖 **AI-powered plan generation** using Groq's LLM models
* 👥 **Human-in-the-loop** approval workflow
* ✏️ **Real-time plan modification** based on user feedback
* 📋 **Clean, step-by-step** plan presentation
* ⚡ **Fast inference** with Groq's LPU technology
* 🔄 **Iterative improvement** with user guidance

## Prerequisites

* Python 3.8 or higher
* Groq API account (free)

## Installation

1.  **Clone or download** the project files.

2.  **Create a virtual environment** (recommended):

    ```bash
    python -m venv planning_env
    
    # Windows
    planning_env\Scripts\activate
    
    # Mac/Linux
    source planning_env/bin/activate
    ```

3.  **Install dependencies**:

    ```bash
    pip install requests python-dotenv
    ```

4.  **Set up environment variables**:
    Create a file named `.env` in the root project directory and add your Groq API key:

    ```text
    GROQ_API_KEY=your_groq_api_key_here
    ```

### Getting Your Groq API Key
1.  Go to the [Groq Console](https://console.groq.com/).
2.  Sign up for a free account.
3.  Navigate to the **API Keys** section.
4.  Create a new API key and copy it to your `.env` file.

## Project Structure

```text
task-planning-system/
├── task_planner.py     # Core planning system with human approval workflow
├── groq_wrapper.py     # Handles communication with Groq API
├── main.py             # Demo application to test the system
├── .env                # Environment variables (You create this)
└── README.md           # This file

### Usage

Run the demo application:

```bash
python main.py
```


🤖 Task Planning System
===================

Available Tasks:
1. Create a marketing plan for a new eco-friendly product
2. Develop a customer feedback analysis system
3. Plan a software development project with agile methodology

Select task (1-3) or 0 for custom: 1
Context (optional): Targeting millennials and Gen Z

🚀 Starting: Create a marketing plan for a new eco-friendly product

Creating plan for: Create a marketing plan for a new eco-friendly product

Initial Plan:
  1. Define target audience and buyer personas
  2. Conduct market research and competitive analysis
  3. Set marketing objectives and KPIs
  4. Develop brand messaging and positioning
  5. Create content marketing strategy
  6. Plan social media marketing campaigns
  7. Set up email marketing and lead nurturing
  8. Establish budget and timeline

Initial Plan Approval Requested:
  1. Define target audience and buyer personas
  2. Conduct market research and competitive analysis
  3. Set marketing objectives and KPIs
  4. Develop brand messaging and positioning
  5. Create content marketing strategy
  6. Plan social media marketing campaigns
  7. Set up email marketing and lead nurturing
  8. Establish budget and timeline

Approve? (y/n/modify): modify
Modification: Add influencer marketing strategy

Revised Plan:
  1. Define target audience and buyer personas
  2. Conduct market research and competitive analysis
  3. Set marketing objectives and KPIs
  4. Develop brand messaging and positioning
  5. Create content marketing strategy
  6. Plan social media marketing campaigns
  7. Develop influencer marketing strategy
  8. Set up email marketing and lead nurturing
  9. Establish budget and timeline

Revised Plan Approval Requested:
  1. Define target audience and buyer personas
  2. Conduct market research and competitive analysis
  3. Set marketing objectives and KPIs
  4. Develop brand messaging and positioning
  5. Create content marketing strategy
  6. Plan social media marketing campaigns
  7. Develop influencer marketing strategy
  8. Set up email marketing and lead nurturing
  9. Establish budget and timeline

Approve? (y/n/modify): y

========================================
Planning Summary
========================================
✅ Success!

Final Plan:
--------------------
1. Define target audience and buyer personas
2. Conduct market research and competitive analysis
3. Set marketing objectives and KPIs
4. Develop brand messaging and positioning
5. Create content marketing strategy
6. Plan social media marketing campaigns
7. Develop influencer marketing strategy
8. Set up email marketing and lead nurturing
9. Establish budget and timeline
--------------------