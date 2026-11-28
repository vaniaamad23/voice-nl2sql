# Voice NL2SQL

Ask questions about cryptocurrency prices in plain English, by typing or by speaking, and get back the SQL, the results table and a chart. A Gemini model writes the SQL, the app runs it against local SQLite databases, and a matplotlib chart is drawn whenever the question asks for one.

Example questions:

- "Plot the closing price of Bitcoin and Ethereum in 2021"
- "What was the highest price USD Coin ever reached?"
- "Bar chart of average trading volume by coin"

## How it works

```
voice or text  ->  speech-to-text (Google Web Speech)
               ->  Gemini writes SQL from a schema-aware prompt
               ->  SQL is repaired: code fences stripped, a misplaced ORDER BY
                   moved after the last UNION, missing table names filled in
               ->  run on four attached SQLite databases (Bitcoin, Ethereum,
                   Chainlink, USD Coin daily prices)
               ->  results table, plus a line, bar, pie or histogram chart
```

The repair step matters in practice: models often put `ORDER BY` inside each part of a `UNION ALL` or leave out the table name after a database alias, and both make SQLite fail. Fixing them before running the query keeps those answers from failing.

## Run it locally

```
pip install -r requirements.txt
python data/build_databases.py
cp .env.example .env        # then add your Gemini API key
streamlit run app.py
```

Voice input needs `ffmpeg` installed. Set `GENAI_MODEL` in `.env` to use a newer Gemini model.

## Deploy with Docker

The app ships with a Docker setup that puts Streamlit behind an nginx reverse proxy with password protection, so it can be hosted on a server without being open to everyone.

```
htpasswd -c .htpasswd yourname     # create a login (never commit this file)
docker compose up --build
```

The app is then available on port 80 behind the login.

## Data

Daily price history (open, high, low, close, volume, market cap) for Bitcoin, Ethereum, Chainlink and USD Coin, from the public Kaggle dataset "Cryptocurrency Historical Prices". The CSVs are in `data/`; the SQLite databases are built from them and not stored in the repository.

Built with Python, Streamlit, Google Gemini, SQLite, pandas, matplotlib, SpeechRecognition, Docker and nginx.
