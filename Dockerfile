FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt

# Copy source — data and model can be mounted via -v at runtime
COPY src/ /app/src/
COPY notebooks/ /app/notebooks/
COPY images/ /app/images/

CMD ["jupyter", "notebook", "--ip=0.0.0.0", "--port=9999", "--allow-root", \
     "--no-browser", "--NotebookApp.token=''", "--NotebookApp.password=''"]
