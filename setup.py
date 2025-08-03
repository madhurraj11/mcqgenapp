from setuptools import find_packages,setup

setup(
    name="mcqgeneratorapp",
    version="0.0.1",
    author="madhur chauhan",
    author_email="madhurchauhan1100@gmail.com",
    install_requires=["openai","langchain","streamlit","python-dotenv","PyPDF2"],
    packages=find_packages()
)