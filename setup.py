from setuptools import setup, find_packages

setup(
    name="signal_ICT_JigarMungra_92510133048",
    version="0.0.1",
    author="Mungra Jigar",
    description="Custom signal processing package demonstrating Signals and Systems concepts",
    packages=find_packages(),
    install_requires=[
        "numpy",
        "matplotlib"
    ],
    python_requires=">=3.8",
)