# START Dockerfile
FROM python:3.10-slim

# 1) System dependencies for audio + ffmpeg
RUN apt-get update && apt-get install -y \
    ffmpeg \
    libportaudio2 \
    portaudio19-dev \
    libasound2-dev \
    python3-dev \
    build-essential \
  && rm -rf /var/lib/apt/lists/*

# 2) Install Python deps
WORKDIR /app
COPY requirements.txt .
RUN pip install --upgrade pip \
 && pip install --no-cache-dir -r requirements.txt

# 3) Copy code and pre-built DBs
COPY . .
RUN python data/build_databases.py

# 4) Expose and run Streamlit
EXPOSE 8501
ENTRYPOINT ["streamlit","run","app.py","--server.port=8501","--server.address=0.0.0.0"]
# END Dockerfile

