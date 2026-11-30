FROM python:3.12-slim
RUN apt-get update && apt-get install -y --no-install-recommends chromium chromium-driver \
    && rm -rf /var/lib/apt/lists/*
RUN pip install --no-cache-dir selenium pytest
WORKDIR /tests
COPY . /tests
CMD ["pytest", "-v", "--junitxml=results/results.xml", "test_site.py"]
