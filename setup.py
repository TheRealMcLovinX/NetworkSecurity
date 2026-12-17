
from setuptools import setup, find_packages
from typing import List

def get_requirements() -> List[str]:
    """Reads the requirements from a file and returns them as a list."""

    requirement_lst = []

    try:
        with open("requirements.txt", 'r') as file:
            lines = file.readlines()

            for line in lines:
                requirement = line.strip()

                # Ignore empty lines and -e .
                if requirement and requirement != '-e .':
                    requirement_lst.append(requirement)

    except FileNotFoundError:
        print("requirements.txt file not found")

    return requirement_lst
setup(
    name="NetworkSecurity",
    version="0.0.1",
    author="Rushda Mariam",
    author_email="rushh.anisk@gmail.com",
    packages=find_packages(),
    install_requires=get_requirements()
)




