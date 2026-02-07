# AI-Powered Learning Path Generator

This Streamlit application generates personalized learning paths for any topic using Google's Gemini AI. It also features webhook integration (e.g., n8n) to send the generated plan to other services.

## Features
- **AI-Generated Learning Paths**: Step-by-step guides, resources, project ideas, and time estimates.
- **Webhook Integration**: Automatically sends the generated path to a configured URL.
- **Streamlit UI**: Clean and easy-to-use interface.

## Setup

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/sreevarshasj/Learning-path-generator.git
    cd Learning-path-generator
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Configure API Key:**
    - Create a file named `.streamlit/secrets.toml` in the project root.
    - Add your Gemini API key:
      ```toml
      GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"
      ```
    - Alternatively, you can set `GEMINI_API_KEY` as an environment variable.

## Usage

Run the Streamlit app:
```bash
streamlit run LPG2.py
```

## Contributing
Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change.
