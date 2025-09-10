from setuptools import setup, find_packages

with open("requirements.txt") as f:
    requirements = [line.strip() for line in f if line.strip() and not line.startswith("#")]

setup(
    name="compound-interest-calculator",
    version="1.0.0",
    description="A simple compound interest calculator with GUI and CLI interfaces",
    long_description=open("README.md").read() if open("README.md", "r").readable() else "",
    long_description_content_type="text/markdown",
    author="Auto-generated",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    python_requires=">=3.8",
    install_requires=[
        # Core dependencies - using standard library only
    ],
    extras_require={
        "dev": requirements,
    },
    entry_points={
        "console_scripts": [
            "calculator=lib.calculator_lib.__main__:main",
        ],
    },
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: End Users/Desktop",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Office/Business :: Financial",
        "Topic :: Scientific/Engineering :: Mathematics",
    ],
)