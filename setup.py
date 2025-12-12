from setuptools import setup, find_packages

setup(
    name="validator",
    version="0.1.0",
    packages=find_packages(),
    python_requires=">=3.7",
    author="Validator Contributors",
    description="A simple data validation library",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    license="MIT",
)

