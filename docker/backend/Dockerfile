FROM python:3.13.3-alpine

ENV PYTHONUNBUFFERED=1

COPY docker/backend/requirements.txt /usr/src/app/requirements.txt
COPY ./backend /usr/src/app/backend
WORKDIR /usr/src/app/backend

ENV PATH="/py/bin:$PATH"
RUN python -m venv /py && \
    pip install --upgrade pip && \
    apk add --update --upgrade --no-cache postgresql-client && \
    apk add --update --upgrade --no-cache --virtual .tmp \
        build-base postgresql-dev

RUN pip install -r /usr/src/app/requirements.txt && apk del .tmp

# Add this to Dockerfile before CMD
RUN addgroup -g 1000 appuser && \
    adduser -D -G appuser -u 1000 appuser

USER appuser

WORKDIR /usr/src/app/backend

CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]