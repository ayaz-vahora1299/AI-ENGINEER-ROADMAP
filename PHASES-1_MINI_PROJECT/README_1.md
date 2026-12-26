
Smart AI Study & Quote Assistant (CLI App)

A Python Command-Line Interface (CLI) application built as the Phase 1 Capstone Project for the AI Engineer Roadmap. This project brings together core Python programming, asynchronous execution, REST API integration, and foundational AI math concepts into a single modular tool.

Key Features

1. Live Motivation API (requests + try-except)
	• Fetches a daily study tip from the Advice Slip API on startup.
	• Includes graceful error handling with an offline fallback message so the app never crashes without internet access.
2. Mini Semantic Note Matcher (NumPy + Cosine Similarity + Softmax)
	• Compares a user's interest vector against pre-defined study topic vectors (Python OOP & APIs, Vectors & Cosine Similarity, and Git & Command Line).
	• Computes Cosine Similarity scores and applies the Softmax function to display confidence percentages and select the best-matching topic.
3. ChatGPT-Style Streaming Output (asyncio)
	• Uses asynchronous programming (async/await) to display the matched study topic with a smooth, word-by-word typing effect.
4. Persistent History Logger (json)
	• Appends every session's fetched advice, matched topic, and confidence score into study_log.json without overwriting previous logs.

Tech Stack & Concepts Covered

• Language: Python 3
• Libraries: requests, numpy, asyncio, json, os
• Core Concepts: Object-Oriented Programming (OOP), REST APIs, Exception Handling, File I/O, Asynchronous Programming, Vector Math (Cosine Similarity & Softmax), and Git/GitHub version control.