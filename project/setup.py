from setuptools import setup, find_packages

setup(
    name="codeinsight",
    version="2.0.0",
    packages=find_packages(),
    entry_points={"console_scripts": ["codeinsight=codeinsight.cli_v2:main"]},
    install_requires=[
        "click>=8.0.0",
        "rich>=13.0.0",
        "psutil>=5.9.0",
        "prompt_toolkit>=3.0.0",
        "aiohttp>=3.9.0",
        "typer>=0.9.0"
    ]
)
