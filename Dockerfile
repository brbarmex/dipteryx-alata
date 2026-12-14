# O KB, já validado, com o motor de consulta e o servidor MCP.
FROM python:3.13-slim
WORKDIR /opt/kb
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY engine ./engine
COPY schema ./schema
COPY kb ./kb
COPY VERSION .
ENV PYTHONPATH=/opt/kb/engine KB_ROOT=/opt/kb PYTHONDONTWRITEBYTECODE=1
RUN python -m kbengine validar && useradd --system kb
USER kb
ENTRYPOINT ["python", "-m", "kbengine"]
CMD ["serve"]
