#!/bin/bash

# Deploy Script for Python Quant Platform

echo "Building Docker Images..."
docker-compose build

echo "Starting Research Environment (JupyterLab)..."
echo "Access at http://localhost:8888"
docker-compose up -d lab

echo "Deployment Complete."
echo "To run a backtest: docker-compose run --rm backtest"
echo "To enter shell:    docker-compose run --rm shell"
