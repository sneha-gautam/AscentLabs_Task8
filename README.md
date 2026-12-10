# AURA ✦ – Your Personal AI Companion

AURA is an AI chatbot built using Python and the Groq API. I made this project as the bonus task (Task 8) of my Python Programming Internship at Ascent Labs.

I wanted to build something beyond a basic chatbot that could remember previous messages during a conversation, answer questions and interact naturally. I created both a terminal version and a web version.

## Features

- AI-powered conversations using GPT-OSS 120B.
- Conversation history during the session.
- Support for English, Hindi and Hinglish.
- Web search and code execution.
- Response time tracking.
- Clear conversation and start a new chat.
- Terminal interface using Rich.
- Interactive web interface using Streamlit.

## Technologies Used

- Python
- Groq API
- GPT-OSS 120B
- Streamlit
- Rich

## How to Run

Install the required libraries:

`pip install -r requirements.txt`

Create your own Groq API key here:

https://console.groq.com/keys

### Terminal Version

Run:

`python main.py`

Enter your API key when prompted.

### Web Version

Run:

`python -m streamlit run app.py`

Enter your API key in the sidebar and start chatting.

An internet connection and a valid Groq API key are required. Tool availability and usage limits depend on your Groq plan.

## What I Learned

Through this project, I learned how to integrate an AI API, manage conversation history, write system prompts and create both terminal and web interfaces.

## Reflection

One of the main challenges was improving the accuracy of AI responses, especially for calculations and dates. I explored web search and code execution to help with this.

In the future, I would like to add long-term memory, local file handling and more advanced AI features to make AURA a personal workspace assistant.

## Developed By

Sneha Gautam  
Python Programming Intern at Ascent Labs

*Think. Explore. Create.*
