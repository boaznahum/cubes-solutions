# Blender as a Python package and what it needs, for server.py; gate.py runs in the same image. Built by setup.sh in Google Cloud.
FROM python:3.13-slim
RUN apt-get update && apt-get install -y --no-install-recommends git ca-certificates libx11-6 libxrender1 libxfixes3 libxi6 \
    libxkbcommon0 libxext6 libsm6 libice6 libgl1 libegl1 libgomp1 && rm -rf /var/lib/apt/lists/*
RUN pip install --no-cache-dir bpy==5.3.1 numpy==2.5.5 pillow==13.0.0 shapely==2.2.0
ENV NVIDIA_DRIVER_CAPABILITIES=all PYTHONUNBUFFERED=1
COPY server.py gate.py pictures.py /app/
CMD ["python3", "/app/server.py"]
