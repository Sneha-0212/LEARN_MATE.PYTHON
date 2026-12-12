# 🎓 LearnMate – Smart Study Assistant

> A modern, beginner-friendly academic productivity and AI study assistant web application built with Python, Streamlit, SQLite, and Natural Language Processing (NLP).

---

## 📌 Project Overview

### 1. Problem Statement
First-year college students often struggle to organize their academic workload because they have multiple subjects, daily assignments, examinations, and strict deadlines. Furthermore, students spend a significant amount of time reading lengthy, dense lecture notes and creating revision materials from scratch.

### 2. Proposed Solution
**LearnMate** solves this problem by providing a centralized study dashboard where students can:
1. **Plan daily study sessions** with dates and times.
2. **Track assignment deadlines** and monitor submission statuses.
3. **Store and organize lecture notes** by subject, with support for uploading `.txt` files.
4. **Summarize lengthy notes** automatically using transparent, explainable Natural Language Processing (Extractive Sentence Scoring).
5. **Generate interactive multiple-choice practice quizzes** from study material with instant scoring and explanations.
6. **Visualize study progress** using dynamic Matplotlib analytics and charts.

---

## 📂 Project Folder Structure

```text
LearnMate_python/
│
├── app.py                   # Main Streamlit web application & user interface
├── database.py              # SQLite database manager (CRUD operations & statistics)
├── nlp_engine.py            # Natural Language Processing engine (Summarizer & Quiz Generator)
├── styles.py                # Modern CSS styling (Blue, Light Purple, and White theme)
├── sample_lecture_note.txt  # Sample study note file for testing file uploads
├── requirements.txt         # Required Python packages
├── learnmate.db             # Auto-generated SQLite database file (created on first run)
└── README.md                # Comprehensive documentation & faculty presentation guide
```

---

## 🔍 Purpose of Each File

| File Name | Purpose |
| :--- | :--- |
| **`app.py`** | The front-end user interface built using **Streamlit**. It controls page layout, sidebar navigation, user input forms, interactive buttons, and displays all 7 modules. |
| **`database.py`** | The data layer built using Python's built-in **`sqlite3`** library. It creates tables (`subjects`, `study_tasks`, `assignments`, `notes`) and manages Create, Read, Update, and Delete (CRUD) operations safely using parameterized queries. |
| **`nlp_engine.py`** | The AI / NLP logic module. Implements text tokenization, keyword extraction using frequency analysis, extractive summarization using sentence scoring, and rule-based multiple-choice question (MCQ) generation. Runs 100% locally with zero paid APIs. |
| **`styles.py`** | Custom CSS styles injected into Streamlit. Implements a modern color palette (Royal Blue `#2563eb`, Light Purple `#8b5cf6`, and Crisp White `#ffffff`), rounded cards, status badges, and responsive layouts. |
| **`sample_lecture_note.txt`** | A ready-to-use sample text file on *Data Structures & Algorithms* that you can upload in the **Smart Notes** module to demonstrate the file upload and AI features. |
| **`requirements.txt`** | Lists the required Python libraries (`streamlit`, `matplotlib`, `nltk`) for quick one-command installation. |

---

## ⚙️ Installation & Setup in VS Code

### Step 1: Open the Project in VS Code
1. Open **Visual Studio Code**.
2. Click on **File** ➔ **Open Folder...**
3. Select the `LearnMate_python` folder (`C:\Users\Sneha\Documents\LearnMate_python`).

### Step 2: Open the Integrated Terminal
- In VS Code, press `Ctrl + ~` (or go to the top menu: **Terminal** ➔ **New Terminal**).

### Step 3: Install Required Libraries
Run the following command in your terminal:
```bash
pip install -r requirements.txt
```
*(If your system uses a specific Python path or alias, you can run: `python -m pip install -r requirements.txt`)*

### Step 4: Run the LearnMate Website
In the terminal, execute:
```bash
python -m streamlit run app.py
```
*(Or simply `streamlit run app.py`)*

### Step 5: Open in Your Web Browser
Streamlit will automatically open your default browser at:
```text
http://localhost:8501
```
If it does not open automatically, copy and paste the URL above into Google Chrome, Microsoft Edge, or any modern web browser.

---

## 🖥️ Website Modules Walkthrough

### 1. 🏠 Home Page
- Displays the website title, welcome message, and academic snapshot cards.
- Shows total subjects, completed tasks, pending assignments, and saved notes.
- Provides interactive module cards giving an overview of the entire system.

### 2. 📅 Study Planner
- Allows students to add new academic subjects.
- Lets students schedule daily study tasks with specific dates and times.
- Features one-click completion toggles (`✅` / `↩️`) and task deletion.
- Filters tasks by **All**, **Pending**, or **Completed**.

### 3. 📝 Assignment Tracker
- Allows students to register homework and project submissions.
- Selects the subject, due date, submission time, and special instructions.
- Real-time status tracker (`Pending`, `In Progress`, `Completed`).
- Automatically displays a red **⚠️ OVERDUE** badge for deadlines that have passed.

### 4. 📚 Smart Notes
- Two tabs: **✍️ Create / Upload Notes** and **📖 View Saved Notes**.
- Supports typing/pasting text directly or uploading a `.txt` file (try uploading `sample_lecture_note.txt`).
- Direct action buttons on each note:
  - **⚡ Summarize**: Instantly loads the note into the AI Summarizer.
  - **🎯 Generate Quiz**: Instantly loads the note into the AI Quiz Generator.
  - **🗑️ Delete Note**: Removes note from SQLite.

### 5. ⚡ AI Notes Summarizer
- Load a saved note with 1-click or paste custom study text.
- Adjust the **Summary Length Ratio** slider (from 20% to 70%).
- Computes and displays:
  - **Extracted Keywords** (displayed as styled tags).
  - **Executive Summary** paragraph.
  - **Key Bullet Points** highlighting central concepts.
  - **Analytics**: Original sentences, summarized sentences, and percentage reduction achieved.

### 6. 🎯 AI Quiz Generator
- Generates 3 to 8 multiple-choice practice questions directly from the text.
- Automatically creates 4 answer options (1 correct answer and 3 realistic distractors).
- Students select their answers and click **Submit Quiz for Evaluation**.
- Automatically grades the quiz, displays a percentage score, and shows detailed explanations referencing the original notes.

### 7. 📊 Study Progress Dashboard
- Displays overall academic metrics.
- Renders two customized **Matplotlib** charts:
  - **Bar Chart:** Study tasks completion ratio (Completed vs Pending).
  - **Pie Chart:** Distribution of study tasks across different subjects.
- Provides study habit recommendations (Active Recall, Pomodoro Technique, Deadline Management).

---

## 🎓 Faculty Presentation & Viva Guide (Q&A)

Here are the most common questions your college faculty may ask, along with clear, technical, and confident answers:

### Q1: What is the architecture of your project?
> **Answer:** *"LearnMate follows a modular 3-tier architecture:
> 1. **Data Layer (`database.py`):** Uses SQLite to manage persistent storage for subjects, tasks, assignments, and notes with ACID compliance and parameterized queries.
> 2. **Logic & AI Layer (`nlp_engine.py`):** Implements Natural Language Processing algorithms for extractive summarization, frequency-based keyword extraction, and pattern-based MCQ generation.
> 3. **Presentation Layer (`app.py` & `styles.py`):** Built with Streamlit for a reactive user interface and custom CSS for responsive styling."*

### Q2: Why did you choose Streamlit instead of Flask or Django?
> **Answer:** *"Streamlit is specifically designed for Data Science and Machine Learning applications in Python. It allows rapid prototyping of reactive web interfaces without writing complex JavaScript boilerplate, while still allowing full custom styling through CSS. It integrates natively with Matplotlib for data visualization."*

### Q3: How does your AI Notes Summarizer work? Is it using an external paid API?
> **Answer:** *"No paid APIs or external servers are used. It runs 100% locally using an **Extractive Text Summarization** algorithm based on Sentence Scoring:
> 1. It tokenizes the raw text into individual sentences and words.
> 2. It filters out common English stopwords (e.g., 'the', 'is', 'at').
> 3. It calculates normalized term frequencies for content words.
> 4. It scores each sentence by summing the word frequencies of its terms and normalizes by sentence length to prevent bias.
> 5. It selects the highest-scoring sentences according to the user's selected compression ratio and arranges them in chronological order."*

### Q4: How does the AI Quiz Generator formulate questions and distractors?
> **Answer:** *"The quiz generator uses rule-based NLP:
> 1. It scans the study material for factual and definitional sentences (identifying patterns like 'is a', 'refers to', or key verbs).
> 2. It identifies the central subject keyword in the sentence and masks it with a blank (`__________`).
> 3. It selects 3 distractors from other keywords discovered within the text and domain vocabulary.
> 4. It shuffles the 4 options randomly so the position of the correct answer varies.
> 5. When the student submits the quiz, it evaluates their choices against the correct answer key and provides the original sentence as the explanation."*

### Q5: How is data safety ensured in SQLite?
> **Answer:** *"All SQL statements in `database.py` use parameterized queries (using `?` placeholders) rather than string concatenation. This prevents SQL injection vulnerabilities and ensures safe handling of special characters."*
