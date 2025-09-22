from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="terminal-video-player",
    version="1.0.0",
    author="SyedAbdul-Rehman",
    author_email="abdulrehman1255211@gmail.com",
    description="A Python-based terminal video player that converts videos into ASCII art",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/SyedAbdul-Rehman/terminal-video-player",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Intended Audience :: End Users/Desktop",
        "Topic :: Multimedia :: Video :: Display",
        "Topic :: Artistic Software",
        "Topic :: Terminals",
    ],
    python_requires=">=3.6",
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "terminal-video-player=terminal_video_player:main",
        ],
    },
    keywords="video, ascii, terminal, art, player, multimedia",
    project_urls={
        "Bug Reports": "https://github.com/SyedAbdul-Rehman/terminal-video-player/issues",
        "Source": "https://github.com/SyedAbdul-Rehman/terminal-video-player",
    },
)