
import streamlit as st

from rag.config import RERANK_TOP_K
from rag.vector_store import index_stats, build_index
from rag.document_loader import load_documents
from rag.preprocess import preprocess_pages
from rag.chunking import chunk_documents
from rag.generation import answer_question


st.set_page_config(
    page_title="TuniGuide AI",
    page_icon="🧭",
    layout="centered"
)

st.title("🧭 TuniGuide ")


# Initialize conversation history
if "history" not in st.session_state:
    st.session_state.history = []


# Sidebar
with st.sidebar:

    st.title("⚙️ Settings")

    st.subheader("🔎 Retrieval settings")

    k = st.slider(
        "Number of final chunks (Top-K)",
        min_value=1,
        max_value=10,
        value=RERANK_TOP_K,
        help="Number of reranked passages sent to the language model."
    )

    diagnostic = st.checkbox(
        "Show retrieved chunks",
        value=True
    )

    st.divider()

    st.subheader("📚 Knowledge base")

    stats = index_stats()
    st.metric("Indexed chunks", stats["n_vectors"])

    if st.button("🔄 Rebuild index", use_container_width=True):

        with st.spinner("Rebuilding knowledge base..."):

            pages = load_documents()
            cleaned = preprocess_pages(pages)
            chunks = chunk_documents(cleaned)
            stats = build_index(chunks)

        st.success(
            f"{stats['n_vectors']} chunks indexed successfully!"
        )

        st.rerun()

    st.divider()

    st.subheader("💬 Conversation")

    if st.button("🗑️ Clear history", use_container_width=True):

        st.session_state.history = []
        st.rerun()


# Display conversation history
for turn in st.session_state.history:

    with st.chat_message("user"):
        st.write(turn["question"])

    with st.chat_message("assistant"):

        st.markdown(turn["answer"])

        # Display sources
        if turn["sources"]:

            st.markdown("**Sources**")

            for source, page in turn["sources"]:
                st.caption(f"📄 {source} — Page {page}")

        # Diagnostic mode
        if diagnostic and turn["chunks"]:

            with st.expander(
                f"🔍 Reranked chunks ({len(turn['chunks'])})"
            ):

                for i, chunk in enumerate(
                    turn["chunks"], start=1
                ):

                    st.markdown(
                        f"**Rank {i}: {chunk['source']} — "
                        f"Page {chunk['page']}**"
                    )

                    st.caption(
                        f"Original similarity: {chunk['score']:.4f}"
                    )

                    st.caption(
                        f"Reranking score: "
                        f"{chunk['rerank_score']:.4f}"
                    )

                    st.text(chunk["text"])

                    if i < len(turn["chunks"]):
                        st.divider()


# User question
question = st.chat_input(
    "Ask me about Tunisian tourism..."
)

if question:

    with st.spinner(
        "Searching documents and generating an answer..."
    ):

        try:
            result = answer_question(question, k)

        except Exception as e:
            st.error(f"An error occurred: {e}")
            st.stop()

    st.session_state.history.append({
        "question": question,
        **result
    })

    st.rerun()
