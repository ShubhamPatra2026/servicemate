from setuptools import setup, find_packages

setup(
    name="servicemate",
    version="0.1.0",
    description="ServiceMate - Tool-using conversational agent with memory",
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    python_requires=">=3.10",
    install_requires=[
        "openai==1.59.6",
        "python-dotenv==1.0.1",
        "pydantic==2.10.5",
        "httpx==0.28.1",
        "tabulate==0.9.0",
    ],
)
