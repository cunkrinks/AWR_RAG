from setuptools import setup, find_packages

setup(
    name="awr-rag-v2",
    version="2.0.0",
    packages=find_packages(),
    install_requires=[
        "pandas",
        "numpy",
        "redis",
        "langchain",
        "langchain-openai",
        "langchain-community",
        "langchain-redis",
        "requests",
    ],
    description="Oracle AWR Miner RAG Toolkit",
    author="Your Name",
)