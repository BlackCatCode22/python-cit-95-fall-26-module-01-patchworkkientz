"""Streamlit dashboard for the local two-agent research assistant."""

from pathlib import Path

import streamlit as st

from agent_engine import (
    DEFAULT_MAX_TOKENS,
    DEFAULT_MODEL_FILE,
    DEFAULT_MODEL_REPO,
    DEFAULT_TEMPERATURE,
    DEFAULT_TOP_P,
    AgentEngine,
    default_model_path,
    download_gguf_model,
    format_file_size,
    list_hugging_face_gguf_files,
    list_local_models,
)

st.set_page_config(page_title="CIT-95 Research Assistant", layout="wide")


def get_engine(model_path):
    """Load a local GGUF model once per selected path in this session."""
    if "engine" not in st.session_state or st.session_state.get("model_path") != model_path:
        st.session_state.engine = AgentEngine(model_path)
        st.session_state.model_path = model_path
    return st.session_state.engine


def main():
    st.title("Local research assistant")
    st.caption("A researcher agent searches the web. A writer agent turns the notes into a report.")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    with st.sidebar:
        st.header("Model")
        st.caption("GGUF files are stored locally in the project's models folder.")
        repo_id = st.text_input(
            "Hugging Face repository",
            value=DEFAULT_MODEL_REPO,
            help="Use an owner/repository ID, for example Qwen/Qwen3-8B-GGUF.",
        )
        if st.button("Find GGUF files", key="find_gguf_files"):
            try:
                with st.spinner("Checking the Hugging Face repository..."):
                    st.session_state.hf_gguf_files = list_hugging_face_gguf_files(repo_id)
                    st.session_state.hf_gguf_repo = repo_id.strip()
                if st.session_state.hf_gguf_files:
                    st.success(f"Found {len(st.session_state.hf_gguf_files)} GGUF file(s).")
                else:
                    st.warning("No GGUF files were found in that repository.")
            except Exception as error:
                st.error(f"Could not list repository files: {error}")

        available_files = []
        if st.session_state.get("hf_gguf_repo") == repo_id.strip():
            available_files = st.session_state.get("hf_gguf_files", [])
        if available_files:
            default_file_index = (
                available_files.index(DEFAULT_MODEL_FILE)
                if DEFAULT_MODEL_FILE in available_files
                else 0
            )
            filename = st.selectbox(
                "GGUF file to download",
                options=available_files,
                index=default_file_index,
                key="listed_gguf_file",
            )
        else:
            filename = st.text_input(
                "GGUF filename",
                value=DEFAULT_MODEL_FILE,
                help="Enter the exact .gguf filename from the repository.",
            )

        if st.button("Download model", type="primary", key="download_gguf"):
            try:
                with st.spinner("Downloading model weights to the models folder..."):
                    downloaded_path = download_gguf_model(repo_id, filename)
                st.session_state.selected_model_path = str(downloaded_path)
                st.success(f"Downloaded {downloaded_path.name} ({format_file_size(downloaded_path)}).")
            except Exception as error:
                st.error(f"Model download failed: {error}")

        model_paths = list_local_models()
        configured_path = default_model_path().resolve()
        if configured_path.is_file() and configured_path not in model_paths:
            model_paths.append(configured_path)
            model_paths.sort()
        if model_paths:
            selected_model_path = st.selectbox(
                "Local GGUF model",
                options=[str(path) for path in model_paths],
                index=(
                    [str(path) for path in model_paths].index(str(configured_path))
                    if configured_path in model_paths
                    else 0
                ),
                format_func=lambda path: (
                    f"{Path(path).name} ({format_file_size(path)})"
                ),
                key="selected_model_path",
            )
            st.caption(f"Selected path: `{selected_model_path}`")
        else:
            selected_model_path = None
            st.info("Download a GGUF model to start chatting.")

        temperature = st.slider(
            "Temperature",
            min_value=0.0,
            max_value=1.0,
            value=DEFAULT_TEMPERATURE,
            step=0.05,
        )
        max_tokens = st.slider(
            "Max tokens",
            min_value=256,
            max_value=2048,
            value=DEFAULT_MAX_TOKENS,
            step=64,
        )
        st.caption(
            "Top-p is fixed at " + str(DEFAULT_TOP_P)
            + ". Context window is 4096 tokens."
        )

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    prompt = st.chat_input("Ask a research question")
    if prompt is None:
        return

    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    if not selected_model_path:
        answer = "Download a GGUF model from the sidebar before asking a question."
        st.session_state.messages.append({"role": "assistant", "content": answer})
        with st.chat_message("assistant"):
            st.warning(answer)
        return

    with st.chat_message("assistant"):
        status_box = st.empty()
        try:
            with st.spinner("Researcher is searching the web..."):
                engine = get_engine(selected_model_path)

                def show_status(text):
                    status_box.info(text)

                report = engine.run(
                    prompt,
                    temperature=temperature,
                    top_p=DEFAULT_TOP_P,
                    max_tokens=max_tokens,
                    on_status=show_status,
                )
            status_box.empty()
            st.markdown(report)
        except Exception as error:
            status_box.empty()
            report = "The assistant stopped with an error: " + str(error)
            st.error(report)

    st.session_state.messages.append({"role": "assistant", "content": report})


if __name__ == "__main__":
    main()
