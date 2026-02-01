FROM python:3.9-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code
COPY src/ ./src/
COPY README.md .

# Expose ports
EXPOSE 8000 8501

# Create startup script
RUN echo '#!/bin/bash\n\
echo "🔥 Starting AI Burnout Detection System..."\n\
echo "📊 Dashboard will be available at: http://localhost:8501"\n\
echo "🚀 API will be available at: http://localhost:8000"\n\
echo "📖 API docs at: http://localhost:8000/docs"\n\
\n\
# Start API server in background\n\
cd /app && python -m uvicorn src.api.app:app --host 0.0.0.0 --port 8000 &\n\
\n\
# Start Streamlit dashboard\n\
cd /app && streamlit run src/dashboard/streamlit_app.py --server.port 8501 --server.address 0.0.0.0\n\
' > /app/start.sh && chmod +x /app/start.sh

CMD ["/app/start.sh"]