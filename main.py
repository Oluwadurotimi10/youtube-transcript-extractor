import re
import yt_dlp
from pathlib import Path


OUTPUT_DIR = Path("transcripts") 
# Create the main output directory
#OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


POPULAR_LANGUAGES = [
    "en", "es", "fr", "pt", "de",
    "it", "zh", "ja", "ko", "ar",
    "hi", "ru", "nl", "sw", "yo",
]

def clean_title(title):
    """ To know which program the meeting falls under """
    # to lower case and removes leading and trailing space
    title = title.lower().strip()

    program_type = title.split("|")[0]
    program_type = program_type.split(" ")
    program_folder =  ("_").join(program_type)
    
    while program_folder[-1] == '_':
        program_folder = program_folder[:-1]

    title = re.sub(r"[^\w\s-]", "", title)
    title= ("_").join(title.split())
        
    return title, program_folder


    
def get_available_languages(video_url: str) -> list[str]:
    """Get languages with manually uploaded or auto-generated subtitles."""

    options = {
        "quiet": True,
        "no_warnings": True,
        "skip_download": True,
        "socket_timeout": 30,
    }

    with yt_dlp.YoutubeDL(options) as ydl:
        info = ydl.extract_info(video_url, download=False)
    
    manual_subtitles = info.get("subtitles") or {}
    automatic_subtitles = info.get("automatic_captions") or {}

    languages = set(manual_subtitles) | set(automatic_subtitles)

    popular = [
        lang for lang in POPULAR_LANGUAGES
        if lang in languages
    ]

    remaining = sorted(languages - set(popular))

    return popular + remaining


def extract_transcript(video_url: str, language: str) -> None:
    try:
        # get video program category
        with yt_dlp.YoutubeDL({"quiet": True}) as ydl:
            info = ydl.extract_info(video_url, download=False)
            title = info.get("title", "unknown_video")

        title, program_dir = clean_title(title)
        
        transcript_dir = OUTPUT_DIR / program_dir
        transcript_dir.mkdir(parents=True, exist_ok=True)

        options = {
            "quiet": True,
            "no_warnings": True,
            "skip_download": True,
            "writesubtitles": True,
            "writeautomaticsub": True,
            "subtitleslangs": [language],
            "subtitlesformat": "srt/best",
            "outtmpl": str(transcript_dir / f"{title}.%(ext)s"),
        }

        with yt_dlp.YoutubeDL(options) as ydl:
            ydl.download([video_url])

        print(f"Transcript {title} saved in: {transcript_dir}")


        return title, transcript_dir
        
    except yt_dlp.utils.DownloadError as error:
        raise RuntimeError(f"Could not extract transcript: {error}") from error
        

def clean_transcript(text: str) -> str:
    """This removes timestamps and gives the transcript"""
    # Remove subtitle sequence numbers
    text = re.sub(r"(?m)^\d+\s*$", "", text)

    # Remove timestamp lines (SRT format)
    text = re.sub(
        r"(?m)^\d{2}:\d{2}:\d{2}[,.]\d{3}\s*-->.*$",
        "",
        text
    )

    # Remove excessive blank lines
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()


def process_transcript(video_url: str, language: str):
    """Extract, clean and save a transcript."""

    title, transcript_dir = extract_transcript(video_url, language)

    subtitle_path = transcript_dir / f"{title}.{language}.srt"
    raw_text = subtitle_path.read_text(encoding="utf-8")
    cleaned_text = clean_transcript(raw_text)

    output_path = transcript_dir / f"{title}_clean.txt"
    output_path.write_text(cleaned_text, encoding="utf-8")

    return title, raw_text, cleaned_text, output_path

    

