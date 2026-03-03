#!/bin/bash
# Environment setup script for Spark-based ML pipeline
# This script prepares environment variables and validates dependencies

echo "Setting up environment for PySpark pipeline..."

# Java setup (adjust path if required)
export JAVA_HOME=/usr/lib/jvm/java-11-openjdk-amd64
export PATH=$JAVA_HOME/bin:$PATH

# Spark setup
export SPARK_HOME=/opt/spark
export PATH=$SPARK_HOME/bin:$PATH

echo "JAVA_HOME set to $JAVA_HOME"
echo "SPARK_HOME set to $SPARK_HOME"

# Validate installations
java -version
spark-submit --version

echo "Environment setup complete."
