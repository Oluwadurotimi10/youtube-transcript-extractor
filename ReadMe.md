# YouTube Transcript Extractor

A lightweight Python application that extracts English subtitles from YouTube videos, cleans the transcript, and makes it available as a downloadable text file.

Users simply provide a YouTube video URL, and the application retrieves available manually uploaded or auto-generated English captions using `yt-dlp`. It then removes subtitle sequence numbers, timestamps, and unnecessary blank lines to produce a clean, readable transcript.

The application provides a simple web interface built with Streamlit, allowing users to submit video links, preview extracted transcripts, and download the cleaned output as a `.txt` file.

### Key Features
- Extract English subtitles from YouTube videos.
- Support manually uploaded and auto-generated captions.
- Clean subtitle files by removing timestamps, sequence numbers, and excess whitespace.
- Preview transcripts directly in the web interface.
- Download cleaned transcripts as text files.
- Organise extracted transcripts into program-specific directories.

### Tech Stack
- **Python** – Core application logic and text processing.
- **yt-dlp** – YouTube video metadata and subtitle extraction.
- **Regular Expressions (Regex)** – Transcript cleaning and filename processing.
- **Streamlit** – Web interface and application deployment.

### Project Goal
To simplify the process of obtaining and preparing YouTube transcripts for further reading, analysis, research, and content processing.