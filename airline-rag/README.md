# Airline HR Policy Question Answering System (LLM + Evaluation Framework)

## Overview
This project is a production-style LLM-powered Question Answering system designed
to answer airline HR policy–related questions.

Unlike basic GenAI demos, this system focuses on:
- Prompt engineering experimentation
- Automated LLM-based response evaluation
- Config-driven, modular architecture

The project was refactored from an experimental Colab notebook into an
industry-standard Python codebase.

---

## Key Features
- Multiple prompt engineering strategies
- Automated evaluation using LLM-as-a-Judge
- Structured scoring (Relevance, Clarity, Policy Alignment, Completeness)
- Clean separation of concerns
- Easy extensibility to full RAG (vector databases)

---

## Architecture

User Question
     ↓
Prompt Variant (Strategy Pattern)
     ↓
LLM Generator (Config-driven)
     ↓
Answer
     ↓
Evaluation Prompt
     ↓
LLM Evaluator
     ↓
Structured Scores

---

## Project Structure

