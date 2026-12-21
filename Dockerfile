ARG PYTHON_VERSION=3.14.11
FROM python:${PYTHON_VERSION}-slim as base

# Prevents Python from writing pyc files.
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Create static files directory
RUN mkdir -p /app/staticfiles

ARG UID=10001
RUN adduser \
    --disabled-password \
    --gecos "" \
    --home "/nonexistent" \
    --shell "/sbin/nologin" \
    --no-create-home \
    --uid "${UID}" \
    appuser

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the source code into the container.
#COPY . .
COPY --chown=appuser:appuser . .

# Give appuser permission to staticfiles
RUN chown -R appuser:appuser /app/staticfiles

# Switch to the non-privileged user to run the application.
USER appuser

EXPOSE 8000

# Run the application.
CMD ["gunicorn", "mysite.wsgi:application", "--bind", "0.0.0.0:8000"]





