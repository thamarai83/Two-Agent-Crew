# Two-Agent-Crew

A CrewAI project that researches current technology news and turns the findings
into a concise five-line newsletter.

## Setup

1. Create and activate a Python virtual environment.
2. Install dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

3. Create a `.env` file in the project directory with your API keys and model:

   ```dotenv
   OPENAI_API_KEY=your-openai-api-key
   SERPER_API_KEY=your-serper-api-key
   MODEL=openai/gpt-4o-mini
   ```

4. Run the crew:

   ```powershell
   python news_crew.py
   ```

Keep `.env` private; it is excluded from Git.
