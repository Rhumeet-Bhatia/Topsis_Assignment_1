from setuptools import setup, find_packages
import os

# Function to read the README file for the long description
def read(fname):
    return open(os.path.join(os.path.dirname(__file__), fname), encoding="utf-8").read()

setup(
    name="Topsis-Rhumeet-102317171", 
    version="1.0.0",
    author="Rhumeet Bhatia",
    author_email="rbhatia_be23@thapar.edu",
    description="A command-line Python package to implement the TOPSIS method.",
    long_description=read('README.md'),
    long_description_content_type="text/markdown",
    license="MIT",
    url="https://github.com/Rhumeet-Bhatia/Topsis_Assignment_1",
    
    packages=find_packages(), 
    
    install_requires=[
        'pandas',
        'numpy',
        'openpyxl', 
    ],
    
    entry_points={
        'console_scripts': [
            'topsis=topsis_rhumeet_102317171.topsis:main',
        ],
    },
    
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Development Status :: 4 - Beta",
        "Intended Audience :: Education",
    ],
    python_requires='>=3.6',
)