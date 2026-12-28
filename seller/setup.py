# Written by codegen/integrations/extras/python/finish.mjs (the Crossly monorepo's tools/sdk-repo): NAME, VERSION
# and REQUIRES come from the generator, the rest is Crossly's package metadata.
from pathlib import Path

from setuptools import setup, find_packages  # noqa: H301

NAME = "crossly"
VERSION = "0.5.0"

REQUIRES = [
  "urllib3 >= 1.25.3",
  "python-dateutil",
]

setup(
    name=NAME,
    version=VERSION,
    description="Official Python client for the Crossly seller API: listings, crossposting, orders, inventory, webhooks.",
    long_description=(Path(__file__).parent / "README.md").read_text(encoding="utf-8"),
    long_description_content_type="text/markdown",
    author="Crossly",
    author_email="support@crossly.net",
    url="https://crossly.net",
    project_urls={
        "Documentation": "https://crossly.net/docs/api-quickstart",
        "API reference": "https://crossly.readthedocs.io/",
        "Source": "https://github.com/crossly-dev/crossly-python",
        "Issues": "https://github.com/crossly-dev/crossly-python/issues",
        "Changelog": "https://github.com/crossly-dev/crossly-python/blob/main/CHANGELOG.md",
        "Sign up": "https://crossly.net/register",
    },
    license="MIT",
    license_files=["LICENSE"],
    keywords=["crossly", "crosslisting", "reselling", "ebay", "poshmark", "mercari", "depop", "sdk", "api"],
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3 :: Only",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
        "Topic :: Office/Business",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    python_requires=">=3.8",
    install_requires=REQUIRES,
    packages=find_packages(exclude=["test", "tests"]),
    include_package_data=True,
)
