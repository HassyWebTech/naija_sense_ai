# naijasense-ai/
# │
# ├── app.py
# ├── data.csv
# ├── requirements.txt
# ├── Dockerfile   ← CONTAINERIZATION
# ├── README.md
# └── solution_paper.md



FROM python:3.11

WORKDIR /app

COPY . .

RUN pip install -r requirements.txt

EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]