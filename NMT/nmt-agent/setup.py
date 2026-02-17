"""Setup script"""
from setuptools import setup, find_packages

setup(
    name="nmt-agent",
    version="1.0.0",
    description="Low-Resource Neural Machine Translation Agent",
    author="Open Source Community",
    license="MIT",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[
        "torch>=2.0.0",
        "transformers>=4.35.0",
        "sentencepiece>=0.1.99",
        "datasets>=2.14.0",
        "sacrebleu>=2.3.1",
        "fasttext-wheel>=0.9.2",
        "fastapi>=0.104.0",
        "uvicorn>=0.24.0",
    ],
    python_requires=">=3.8",
)
