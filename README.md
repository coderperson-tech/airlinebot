# SkyNova Airline Q&A Bot

A Streamlit chat app that uses OpenAI to answer questions from
`Airline_QA_Dataset_for_LLM_Training.xlsx`. It reads the 50 question-and-answer
records in the workbook's `QA Dataset` sheet and sends them as reference context
with each question. The workbook describes fictional SkyNova Airways policies.

## Run locally

1. Install Python dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

2. Set `OPENAI_API_KEY` in your environment, or add it to `.env`:

   ```text
   OPENAI_API_KEY=your-openai-api-key
   ```

3. Start the app:

   ```powershell
   streamlit run app.py
   ```

Streamlit opens the local app in your browser. The app also reads `.env.txt` for
compatibility with the original local setup.

## Deploy on Streamlit Community Cloud

1. Push this repository to GitHub. Keep `.env`, `.env.txt`, and
   `.streamlit/secrets.toml` out of Git; they are ignored.
2. In Streamlit Community Cloud, create an app from the repository's `main`
   branch and set the main file path to `app.py`.
3. In the app's **Advanced settings → Secrets**, add:

   ```toml
   OPENAI_API_KEY = "your-openai-api-key"
   ```

4. Deploy. The workbook must remain in the repository root beside `app.py`.

The API key is read by the server-side app and is never displayed in the chat
page. Do not commit API keys or Streamlit secrets to GitHub.
