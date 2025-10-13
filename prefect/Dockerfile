FROM prefecthq/prefect:3-latest
WORKDIR /app
COPY . /app
RUN pip install --no-cache-dir -r requirements.txt
ENV PYTHONPATH="/app"

# CMD ["sh", "-c", "prefect server start --host 0.0.0.0 & \
#   sleep 15 && \
#   python train_pipeline/run.py && \
#   python predict_pipeline/run.py"]

#CMD ["sh", "-c", "prefect server start --host 0.0.0.0 & \
  #sleep 15 && \
  #python serve_flows.py"]

CMD prefect server start --host 0.0.0.0 & sleep 15 && prefect worker start -p default-process-pool
