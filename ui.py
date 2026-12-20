import streamlit as st

from agents import build_reader_agent, build_search_agent, writer_chain, critic_chain

st.set_page_config(page_title="Multi-Agent Research", page_icon="🔎", layout="wide")


def as_text(x) -> str:
    """Normalize agent / chain output (str, AIMessage, list of blocks) to plain text."""
    if x is None:
        return ""
    if isinstance(x, str):
        return x
    content = getattr(x, "content", x)
    if isinstance(content, list):
        return "\n".join(
            b.get("text", "") if isinstance(b, dict) else str(b) for b in content
        )
    return str(content)


def run_with_ui(topic: str) -> dict:
    """Same steps as pipeline.run_research_pipeline, but reports progress to the UI."""
    state = {}

    with st.status("Running research pipeline...", expanded=True) as status:
        # Step 1 - search
        st.write("🔎 **Step 1/4** – Search agent is working...")
        search_agent = build_search_agent()
        res = search_agent.invoke(
            {"messages": [("user", f"Find recent, reliable and detailed information about: {topic}")]}
        )
        state["search_results"] = as_text(res["messages"][-1].content)

        # Step 2 - reader
        st.write("📖 **Step 2/4** – Reader agent is scraping the best source...")
        reader_agent = build_reader_agent()
        res = reader_agent.invoke(
            {
                "messages": [
                    (
                        "user",
                        f"Based on the following search results about '{topic}', "
                        f"pick the most relevant URL and scrape it for deeper content.\n\n"
                        f"Search Results:\n{state['search_results'][:800]}",
                    )
                ]
            }
        )
        state["scraped_content"] = as_text(res["messages"][-1].content)

        # Step 3 - writer
        st.write("✍️ **Step 3/4** – Writer is drafting the report...")
        research_combine = (
            f"SEARCH Results :\n {state['search_results']}\n\n"
            f"Detailed Scraped content : \n {state['scraped_content']}"
        )
        state["report"] = as_text(
            writer_chain.invoke({"topic": topic, "research": research_combine})
        )

        # Step 4 - critic
        st.write("🧐 **Step 4/4** – Critic is reviewing the report...")
        state["feedback"] = as_text(critic_chain.invoke({"report": state["report"]}))

        status.update(label="Research complete ✅", state="complete", expanded=False)

    return state


# ---------------- UI ----------------
st.title("🔎 Multi-Agent AI Research")
st.caption("Search agent → Reader agent → Writer → Critic")

if "state" not in st.session_state:
    st.session_state.state = None
    st.session_state.topic = ""

with st.form("topic_form"):
    topic = st.text_input("Research topic", placeholder="e.g. Latest advances in solid-state batteries")
    submitted = st.form_submit_button("Run research", type="primary")

if submitted:
    if not topic.strip():
        st.warning("Please enter a topic.")
    else:
        try:
            st.session_state.state = run_with_ui(topic.strip())
            st.session_state.topic = topic.strip()
        except Exception as e:
            st.session_state.state = None
            st.error("Pipeline failed.")
            st.exception(e)

state = st.session_state.state
if state:
    st.subheader(f"Results for: {st.session_state.topic}")
    tab_report, tab_feedback, tab_search, tab_scrape = st.tabs(
        ["📝 Final report", "🧐 Critic feedback", "🔎 Search results", "📖 Scraped content"]
    )
    with tab_report:
        st.markdown(state["report"])
        st.download_button(
            "Download report (.md)",
            state["report"],
            file_name="research_report.md",
            mime="text/markdown",
        )
    with tab_feedback:
        st.markdown(state["feedback"])
    with tab_search:
        st.markdown(state["search_results"])
    with tab_scrape:
        st.markdown(state["scraped_content"])