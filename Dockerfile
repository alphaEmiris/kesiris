FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app


# ============================================================
# SYSTEM DEPENDENCIES
# ============================================================

RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        gcc \
        libpq-dev \
    && rm -rf /var/lib/apt/lists/*


# ============================================================
# PYTHON
# ============================================================

RUN pip install --no-cache-dir --upgrade pip


COPY requirements.txt /app/


RUN pip install \
    --no-cache-dir \
    -r requirements.txt


# ============================================================
# PROJECT
# ============================================================

COPY . /app/


# ============================================================
# STATIC FILES
# ============================================================

RUN python manage.py collectstatic --noinput


# ============================================================
# PORT
# ============================================================

EXPOSE 8000


# ============================================================
# GUNICORN
# ============================================================

CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "3", "--timeout", "120", "kesiris.wsgi:application"]