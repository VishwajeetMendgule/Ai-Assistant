# Shanti AI Voice Assistant

## Overview

> **🚧 Version 2.0 is currently in progress.**\
> The project is being redesigned from a rule-based voice assistant into
> a modular **Agentic AI** system with dynamic LLM tool calling, tool
> registry, memory, planning, RAG, and MCP support.

Shanti is a Python-based AI Voice Assistant that can: - Listen to voice
commands using speech recognition - Open applications and websites -
Play songs on YouTube - Tell the current time and date - Fetch weather
information - Answer general questions using an LLM through the Groq API

## Features

-   Voice command recognition
-   Text-to-Speech responses
-   Website and application launcher
-   Weather information
-   YouTube music playback
-   AI-powered chat responses
-   Extensible Apps & Sites configuration

## Project Structure

``` text
.
├── Main.py            # Main voice assistant application
├── Chat.py            # AI chat integration using Groq API
├── Apps&Sites.txt     # Applications and websites mapping
├── test.py            # Testing and utility scripts
├── Prompt.txt         # Input prompt file (used by Chat.py)
└── README.md
```

## Prerequisites

-   Python 3.10+
-   Microphone
-   Internet connection

## Python Packages

Install the required packages:

``` bash
pip install -r Requirements.txt
```

## API Configuration

### Groq API

Open `Chat.py` and replace the API key:

``` python
client = Groq(api_key="YOUR_GROQ_API_KEY")
```

Generate a key from the Groq Console and keep it private.

### Weather API

Open `Main.py` and replace:

``` python
key = "YOUR_WEATHER_API_KEY"
```

with your WeatherAPI key.

## Apps & Sites Configuration

Edit `Apps&Sites.txt`:

``` text
youtube = https://www.youtube.com
instagram = https://www.instagram.com
linkedin = https://www.linkedin.com
```

Format:

``` text
application_or_site_name = url
```

For desktop applications:

``` text
notepad = None
```

## Running the Application

Start the assistant:

``` bash
python Main.py
```

The assistant will greet you and begin listening for commands.

## Example Commands

### Open Applications

-   Open Notepad
-   Open Chrome
-   Open WhatsApp

### Open Websites

-   Open YouTube
-   Open Instagram
-   Open LinkedIn

### Media

-   Play Believer
-   Play Shape of You

### Utility Commands

-   What is the time?
-   What is today's date?
-   Weather in Pune

### AI Queries

Ask any general question and the assistant will use the LLM to generate
a response.

## Important File Path Changes

Before running:

1.  Update all local file paths.
2.  Ensure `Prompt.txt` exists if using `Chat.py` directly.
3.  Verify `Apps&Sites.txt` is in the project root.
4.  Confirm microphone permissions are enabled.

## Security Recommendations

-   Never commit API keys to GitHub.
-   Store secrets in a `.env` file.
-   Add `.env` to `.gitignore`.
-   Rotate exposed API keys immediately.

Example:

``` env
GROQ_API_KEY=your_key_here
WEATHER_API_KEY=your_key_here
```

## Future Enhancements

### Version 2.0 (In Progress) 🚧

-   Dynamic LLM Tool Calling
-   Tool Registry using JSON definitions
-   Modular Plugin Architecture
-   Conversation Memory
-   RAG Integration
-   MCP (Model Context Protocol) Support
-   Multi-step Reasoning (ReAct)
-   Local & Cloud LLM Support
-   Improved Error Handling and Logging
-   AWS Deployment Ready