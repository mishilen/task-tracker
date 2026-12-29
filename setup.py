from setuptools import setup, find_packages

setup(
    name="Task Tracker",
    version="0.1",
    py_modules=["tasktracker"],
    entry_points={
        "console_scripts": [
            "tasktracker=tasktracker:main",
        ],
    },
    author="Mishal",
    description="CLI based application for tracking your current tasks.",
    long_description=open("README.md").read() if open("README.md", "r", encoding="utf-8") else ""
)