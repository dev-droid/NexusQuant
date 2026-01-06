# Copyright (c) 2026 NexusQuant Contributors. All rights reserved.
# Licensed under the MIT License. See LICENSE file in the project root for full license information.

from setuptools import setup, find_packages

setup(
    name="nexus-quant",
    version="1.0.0",
    description="A modular quantitative finance platform for research and trading",
    author="NexusQuant Team",
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    python_requires=">=3.10",
    install_requires=[
        "numpy>=1.24.0",
        "pandas>=2.0.0",
        "polars>=0.18.0",
        "yfinance>=0.2.0",
        "alpaca-py>=0.8.0",
        "scipy>=1.10.0",
        "matplotlib>=3.7.0",
        "pyarrow>=12.0.0",
        "pyyaml>=6.0",
        "backtrader>=1.9.78.123",
    ],
    extras_require={
        "dev": ["pytest>=7.3.0", "black", "flake8"],
        "research": ["vectorbt>=0.24.0", "jupyterlab"],
    },
)
