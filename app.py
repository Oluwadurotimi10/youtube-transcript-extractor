import streamlit as st

from main import get_available_languages, process_transcript


st.set_page_config(
    page_title="YouTube Transcript Extractor",
    page_icon="🎙️",
    layout="centered",
)

st.title("🎙️ YouTube Transcript Extractor")

st.write(
    "Extract, clean and download subtitles from YouTube videos."
)

video_url = st.text_input(
    "YouTube video URL",
    placeholder="Paste your YouTube link here...",
)

# Initialise session state
if "available_languages" not in st.session_state:
    st.session_state.available_languages = []

if "checked_url" not in st.session_state:
    st.session_state.checked_url = ""


# Find available languages
if st.button("Check available languages", use_container_width=True):

    if not video_url.strip():
        st.warning("Please enter a YouTube URL.")

    else:
        try:
            with st.spinner("Checking available subtitles..."):
                languages = get_available_languages(video_url.strip())

            st.session_state.available_languages = languages
            st.session_state.checked_url = video_url.strip()

            if not languages:
                st.warning("No subtitles are available for this video.")
            else:
                st.success(f"Found {len(languages)} available languages.")

        except Exception as error:
            st.error(f"Could not retrieve languages: {error}")


# Language selection and extraction
if (
    st.session_state.available_languages
    and st.session_state.checked_url == video_url.strip()
):

    selected_language = st.selectbox(
        "Select transcript language",
        options=st.session_state.available_languages,
        key="selected_language"
    )

    if st.button(
        "Extract transcript",
        type="primary",
        use_container_width=True,
    ):

        try:
            with st.spinner("Extracting transcript..."):

                title, raw_text, cleaned_text, output_path = process_transcript(
                    video_url.strip(),
                    selected_language
                )

            st.success("Transcript extracted successfully!")

            st.subheader(title)

            st.text_area(
                "Transcript preview",
                value=cleaned_text,
                height=400,
            )

            st.download_button(
                label="Download Cleaned Transcript",
                data=cleaned_text,
                file_name=output_path.name,
                mime="text/plain",
                use_container_width=True,
            )

            st.download_button(
                label="Download Transcript with Timestamp",
                data=raw_text,
                file_name=output_path.name,
                mime="application/x-subrip",
                use_container_width=True,
            )
            
            

        except Exception as error:
            st.error(f"Something went wrong: {error}")
