
import streamlit as st

from main import process_transcript


st.set_page_config(
    page_title="YouTube Transcript Extractor",
    page_icon="🎙️",
    layout="centered",
)

st.title("🎙️ YouTube Transcript Extractor")

st.write(
    "Extract English subtitles from YouTube videos, "
    "clean them and download the transcript."
)

video_url = st.text_input(
    "YouTube video URL",
    placeholder="Paste your YouTube link here...",
)

if st.button("Extract transcript", type="primary", use_container_width=True):

    if not video_url.strip():
        st.warning("Please enter a YouTube URL.")

    else:
        try:
            with st.spinner("Extracting transcript..."):
                title, raw_text, cleaned_text, output_path = process_transcript(
                    video_url.strip()
                )

            st.success("Transcript extracted successfully!")

            st.subheader(title)

            st.text_area(
                "Cleaned transcript",
                value=cleaned_text,
                height=400,
            )

            st.download_button(
                label="Download Cleaned transcript",
                data=cleaned_text,
                file_name=f"{title}_clean.txt",
                mime="text/plain",
                use_container_width=True,
            )

            st.download_button(
                label="Download Transcript with TimeStamp",
                data=raw_text,
                file_name=f"{title}.en.srt",
                mime="application/x-subrip",
                use_container_width=True,
            )


        except (RuntimeError, FileNotFoundError) as error:
            st.error(str(error))

        except Exception as error:
            st.error(f"Something went wrong: {error}")

