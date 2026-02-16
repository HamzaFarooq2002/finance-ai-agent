# Finance AI Agent

A deterministic financial AI agent built using Python and Google Gemini with tool-calling architecture.

## Overview

This project demonstrates a production-style AI agent where:

- The LLM handles natural language understanding.
- Python handles deterministic financial calculations.
- Tool-calling prevents hallucinated math.
- Outputs are structured and auditable.

## Features

- Net Profit Calculation
- Profit Margin Analysis
- Debt-to-Equity Ratio
- ROI Calculation
- Deterministic financial tooling
- CLI-based interaction

## Architecture

User Input  
→ LLM Intent Detection  
→ Tool Call  
→ Deterministic Calculation  
→ Structured Financial Response

## Tech Stack

- Python
- Google Gemini API
- Tool Calling
- CLI Interface

## Why This Matters

In finance, correctness and auditability matter more than creativity.  
This project demonstrates separation of concerns between LLM reasoning and deterministic financial logic.

## Example Query

Revenue is 2M and expenses are 1.4M. Analyze profitability.
