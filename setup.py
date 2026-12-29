from setuptools import setup, find_packages

setup(
    name="main",
    version="0.1",
    py_modules=["main"],
    entry_points={
        "console_scripts": [
            "main=main:main",
        ],
    },
    author="Mishal",
    description="CLI based application for tracking your current tasks.",
    long_description=open("README.md").read() if open("README.md", "r", encoding="utf-8") else ""
)