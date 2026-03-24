FOA Ingestion Engine: GSoC 2026 Screening Task
Applicant: Kommu Hemasree
Project: AI-Powered Funding Intelligence (ISSR)
Overview
This repository contains a modular Python-based ingestion pipeline designed to automate the discovery and structuring of Funding Opportunity Announcements (FOAs). The tool bridges the gap between unstructured web content and actionable data by extracting key metadata and applying semantic tags for institutional research matching.

Core Features
Resilient Scraping: Implements custom headers to bypass common bot-detection and regional 404/403 errors.

Structured Normalization: Outputs consistent, schema-valid JSON and CSV files.

Rule-Based Semantic Tagging: Automatically categorizes opportunities into domains like AI/ML, Research & Development, and Financial Support based on content analysis.

Error Handling: Robust exception catching for network timeouts and parsing failures.

Technical Implementation Note
During development, I encountered regional geo-fencing on US-based sites (Grants.gov and NSF). To ensure a functional and verifiable screening task, I adapted the parsing logic to support UKRI (UK Research and Innovation). The script is architected to be modular, allowing for additional parsers to be added as the project scales into the 12-week GSoC cycle.

Getting Started
1. Prerequisites
Ensure you have Python 3.10+ installed. (Note: I recently submitted PR #42 to the ISSR monorepo to ensure compatibility for Windows users on Python 3.12).

2. Installation
Clone this directory and install the required processing libraries:

Bash
pip install -r requirements.txt
3. Usage
Run the ingestion script by providing a target FOA URL and an output directory:

Bash
python main.py --url "https://www.ukri.org/opportunity/fundamental-ai-research-lab/" --out_dir ./out
Output Schema
The script generates two files in the ./out folder:

foa.json: Ideal for NoSQL ingestion and web-based dashboards.

foa.csv: Optimized for spreadsheet-based research development workflows.

Project Structure
main.py: The core logic for ingestion, parsing, and tagging.

requirements.txt: Minimal dependencies (Requests, BeautifulSoup4).

out/: Directory containing sample successful ingestion results.