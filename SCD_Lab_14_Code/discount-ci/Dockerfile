FROM python:3.14-slim-trixie
WORKDIR /app
COPY discount.py main.py ./
RUN useradd --uid 10001 --no-create-home app
USER app
CMD ["python", "main.py", "200", "10"]
