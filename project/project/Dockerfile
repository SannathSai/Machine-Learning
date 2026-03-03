FROM openjdk:11-jdk-slim

# Install Python and utilities
RUN apt-get update && apt-get install -y \
    python3 \
    python3-pip \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Install PySpark and Python dependencies
RUN pip3 install pyspark==3.5.0 pandas numpy matplotlib pytest

# Set environment variables
ENV PYSPARK_PYTHON=python3
ENV PYSPARK_DRIVER_PYTHON=python3

WORKDIR /app

# Copy project files
COPY . /app

CMD ["python3"]