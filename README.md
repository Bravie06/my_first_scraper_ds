# Welcome to My First Scraper Ds
***

## Task
The problem is to automatically fetch the top 25 trending GitHub repositories from a static HTML snapshot and convert them into a clean CSV, and the challenge lies in correctly requesting the page, parsing messy HTML, extracting structured data, and handling edge cases reliably with Python.

## Description
I solved the problem by sending an HTTP GET request to the static GitHub trending URL, parsing the HTML with BeautifulSoup to locate each repository row, transforming those elements into structured dictionaries containing developer, repository name and stars, then finally formatting that structured list into a properly comma-separated CSV string.

## Installation
To install and run this project, you simply need Python3 on your machine, then install the dependencies with pip install requests beautifulsoup4, place the provided code in a file like github_trending.py inside your working directory, and execute python github_trending.py from a terminal, so no npm, make or make re are required.

## Usage
The program works by requesting the static GitHub trending page, parsing its HTML to locate each repository row, extracting the developer name, repository name and number of stars, then transforming this information into a structured list of dictionaries before finally converting everything into a properly formatted CSV string for output.
```
./my_project.py
```

### The Core Team
Richinel_m and Bill_t


<span><i>Made at <a href='https://qwasar.io'>Qwasar SV -- Software Engineering School</a></i></span>
<span><img alt='Qwasar SV -- Software Engineering School's Logo' src='https://storage.googleapis.com/qwasar-public/qwasar-logo_50x50.png' width='20px' /></span>
