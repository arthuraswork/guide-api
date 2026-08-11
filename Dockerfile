FROM python:3.14-slim

WORKDIR /app

COPY pyproject.toml README.md ./

RUN pip install --no-cache-dir -e .

COPY . .

RUN apk update && apk add --no-cache \
    build-base \
    git \
    postgresql-dev \
    clang18 \
    llvm18-dev

RUN git clone --depth 1 https://github.com/pgvector/pgvector.git \
    && cd pgvector \
    && make \
    && make install \
    && cd .. \
    && rm -rf pgvector

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]