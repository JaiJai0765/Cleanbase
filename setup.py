
from setuptools import setup, find_packages
from pathlib import Path

README = Path(__file__).resolve().parent / "README.md"

setup(
    name="cleanbaseically",
    version="0.1.0",
    author="CleanBaseically",
    description="A Python library for data cleaning and preprocessing.",
    long_description=README.read_text(encoding="utf-8"),
    long_description_content_type="text/markdown",
    packages=find_packages(include=["cleanbase", "cleanbase.*"]),
    install_requires=["pandas"],
    python_requires=">=3.10",
    license="MIT",
    license_files=["LICENSE"],
    classifiers=[
        "Programming Language :: Python :: 3",
        "Operating System :: OS Independent",
        "Topic :: Scientific/Engineering :: Information Analysis",
    ],
)