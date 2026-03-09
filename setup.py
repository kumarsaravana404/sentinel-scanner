from setuptools import setup, find_packages

setup(
    name="sentinel-ai-scanner",
    version="1.0",
    packages=find_packages(),
    py_modules=["sentinel_cli"],
    install_requires=[
        "requests",
        "colorama",
        "scikit-learn",
        "numpy"
    ],
    entry_points={
        "console_scripts": [
            "sentinel=sentinel_cli:main"
        ]
    },
)
