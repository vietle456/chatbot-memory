# AI Chatbot with Memory

A simple AI chatbot application featuring both a command-line interface and a web-based UI built with Streamlit. The chatbot uses the `openai` Python client to interact with the HuggingFace Router, specifically utilizing the `gpt-oss-120b:groq` model. It also includes a basic memory management system to maintain conversation context.

## Features

*   **Command-Line Interface:** Run `chatbot.py` for a simple text-based chat experience in your terminal.
*   **Web UI:** Run `streamlit_app.py` for a modern, interactive web interface with features like system prompt configuration and chat history clearing.
*   **Conversation Memory:** The chatbot remembers previous messages in the current session to provide context-aware responses.
*   **HuggingFace Router Integration:** Connects to open-source models via the HuggingFace Router using the standard OpenAI API client structure.

## Project Structure

*   `chatbot.py`: Contains the core logic for API interaction and the command-line interface.
*   `streamlit_app.py`: The Streamlit web application with a styled UI.
*   `utils/memory.py`: Defines the `MemoryManagement` class for handling the conversation history.
*   `requirements.txt`: Lists the Python dependencies.
*   `.env`: (Required, not included) Should contain your HuggingFace API token.

## Prerequisites

*   Python 3.7+
*   A HuggingFace API token (`HF_TOKEN`)

## Setup

1.  **Clone or download the repository.**
2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
    *(Optional but recommended: Create and activate a virtual environment before installing dependencies.)*
3.  **Environment Variables:**
    Create a `.env` file in the root directory and add your HuggingFace token:
    ```
    HF_TOKEN=your_huggingface_token_here
    ```

## Usage

### Web Interface (Streamlit)

To launch the web interface, run:
```bash
streamlit run streamlit_app.py
```
This will open the application in your default web browser. You can adjust the "System Prompt" from the sidebar to change the AI's behavior.

### Command-Line Interface

To use the chatbot in your terminal, run:
```bash
python chatbot.py
```
Type your messages and press Enter. Type `quit` to exit the chat.
