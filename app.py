"""FileFlow: CRUD operations with Python file handling and Streamlit."""

from pathlib import Path

import streamlit as st

# All files live in this folder, so the app cannot touch anything outside it
BASE_DIR = Path(__file__).parent / "my_files"
BASE_DIR.mkdir(exist_ok=True)

st.set_page_config(page_title="FileFlow | Python File Manager", page_icon="🗂️", layout="centered")

st.markdown(
    """
    <style>
    /* Animated dark background */
    .stApp {
        background:
            radial-gradient(circle at 15% 20%, rgba(124,58,237,.38), transparent 40%),
            radial-gradient(circle at 85% 15%, rgba(6,182,212,.25), transparent 38%),
            radial-gradient(circle at 70% 85%, rgba(219,39,119,.26), transparent 42%),
            #0B0F1F;
        background-size: 140% 140%;
        background-attachment: fixed;
        animation: drift 18s ease-in-out infinite alternate;
        color: #E5E7EB;
        color-scheme: dark;
    }
    @keyframes drift {from {background-position: 0% 0%;} to {background-position: 100% 100%;}}
    [data-testid="stHeader"] {background: transparent;}
    .block-container {max-width: 820px; padding-top: 3rem;}

    /* Header card */
    .hero {
        background: linear-gradient(120deg, rgba(79,70,229,.85), rgba(124,58,237,.75) 55%, rgba(219,39,119,.75));
        border: 1px solid rgba(255,255,255,.18); border-radius: 22px;
        padding: 32px 36px; margin-bottom: 20px; color: white;
        box-shadow: 0 18px 50px rgba(124,58,237,.35);
    }
    .hero h1 {color: white; margin: 0; padding: 0; font-size: 2.6rem;}
    .hero p {color: white; margin: 8px 0 14px; opacity: .92;}
    .chip {
        display: inline-block; background: rgba(255,255,255,.18); border-radius: 99px;
        padding: 4px 14px; margin: 0 6px 6px 0; font-size: .8rem;
    }

    /* Glass cards */
    [data-testid="stMetric"], [data-testid="stForm"] {
        background: rgba(255,255,255,.06); border: 1px solid rgba(255,255,255,.14);
        border-radius: 16px; backdrop-filter: blur(12px);
    }
    [data-testid="stMetric"] {padding: 14px 18px; transition: transform .2s;}
    [data-testid="stMetric"]:hover {transform: translateY(-3px); border-color: #A78BFA;}

    /* Text */
    .stApp label, .stApp label p, [data-testid="stMetricLabel"] p,
    [data-testid="stMetricValue"], [data-testid="stCaptionContainer"] p,
    [data-testid="stAlert"] p {color: #E5E7EB !important;}

    /* Inputs, dropdown and file preview */
    .stApp [data-baseweb="input"], .stApp [data-baseweb="base-input"],
    .stApp [data-baseweb="textarea"], .stApp [data-baseweb="select"] > div,
    .stApp input, .stApp textarea {
        background-color: #151A30 !important; color: #F9FAFB !important;
    }
    .stApp input::placeholder, .stApp textarea::placeholder {color: #8B93B0 !important;}
    [data-baseweb="popover"] ul {background: #151A30 !important;}
    [data-baseweb="popover"] li {color: #F9FAFB !important;}
    [data-baseweb="popover"] li:hover {background: #2A2F55 !important;}
    [data-testid="stCode"] pre {background: #080B17 !important;}
    [data-testid="stCode"] code {color: #E5E7EB !important;}

    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {gap: 8px;}
    .stTabs [data-baseweb="tab"] {flex: 1; justify-content: center; font-weight: 600; color: #C7CBE0;}
    .stTabs [aria-selected="true"] {color: #C4B5FD;}
    [data-baseweb="tab-highlight"] {background-color: #A78BFA;}

    /* Buttons */
    .stButton button, .stFormSubmitButton button, .stDownloadButton button {
        background: #1E2442; border: 1px solid #3B426B; color: #F9FAFB;
        border-radius: 12px; font-weight: 600; transition: all .2s;
    }
    [data-testid^="stBaseButton-primary"]:not(:disabled) {
        background: linear-gradient(120deg, #6366F1, #A855F7, #EC4899); border: none; color: white;
    }
    .stApp button:not(:disabled):hover {box-shadow: 0 0 22px rgba(168,85,247,.55); color: white;}
    .stApp button:disabled {opacity: .45;}
    </style>
    <div class="hero">
        <h1>🗂️ FileFlow</h1>
        <p>Create, read, update and delete text files from one clean dashboard.</p>
        <span class="chip">Python</span><span class="chip">Streamlit</span>
        <span class="chip">pathlib</span><span class="chip">File Handling</span>
    </div>
    """,
    unsafe_allow_html=True,
)


def list_files():
    return sorted(p.name for p in BASE_DIR.iterdir() if p.is_file() and not p.name.startswith("."))


def safe_path(name):
    """Return a path inside BASE_DIR, or raise an error for an invalid name."""
    name = name.strip()
    if not name or name.startswith(".") or Path(name).name != name:
        raise ValueError("Enter a simple file name such as notes.txt (no folders).")
    return BASE_DIR / name


def done(message):
    """Remember a success message, then refresh the page."""
    st.session_state["flash"] = message
    st.rerun()


if "flash" in st.session_state:
    st.success(st.session_state.pop("flash"), icon="✅")

files = list_files()
total_bytes = sum((BASE_DIR / f).stat().st_size for f in files)

col1, col2 = st.columns(2)
col1.metric("📄 Total files", len(files))
col2.metric("💾 Storage used", f"{total_bytes / 1024:.2f} KB")

create_tab, read_tab, update_tab, delete_tab = st.tabs(
    ["➕ Create", "📖 Read", "✏️ Update", "🗑️ Delete"]
)

# CREATE
with create_tab:
    with st.form("create_form"):
        name = st.text_input("File name", placeholder="notes.txt")
        data = st.text_area("Content", placeholder="Start typing...", height=180)
        submitted = st.form_submit_button("Create file", type="primary", use_container_width=True)
    if submitted:
        try:
            path = safe_path(name)
            with open(path, "x", encoding="utf-8") as fs:  # "x" never overwrites
                fs.write(data)
            done(f"{path.name} created successfully.")
        except FileExistsError:
            st.warning("A file with this name already exists.")
        except (OSError, ValueError) as err:
            st.error(f"Could not create the file: {err}")

# READ
with read_tab:
    if not files:
        st.info("No files yet. Create your first one.")
    else:
        choice = st.selectbox("Choose a file", files, key="read_file")
        try:
            content = (BASE_DIR / choice).read_text(encoding="utf-8")
            st.code(content or "(empty file)", language=None)
            st.caption(f"{len(content.split())} words · {len(content)} characters")
            st.download_button("⬇️ Download", content, file_name=choice, use_container_width=True)
        except (OSError, UnicodeDecodeError) as err:
            st.error(f"Could not read the file: {err}")

# UPDATE
with update_tab:
    if not files:
        st.info("No files to update yet.")
    else:
        choice = st.selectbox("Choose a file", files, key="update_file")
        action = st.radio("Action", ["Rename", "Append", "Overwrite"], horizontal=True)
        path = BASE_DIR / choice

        with st.form("update_form", clear_on_submit=False):
            if action == "Rename":
                value = st.text_input("New file name", placeholder="new_name.txt")
            elif action == "Append":
                value = st.text_area("Text to add at the end", height=150)
            else:
                st.caption("⚠️ This replaces everything in the file.")
                value = st.text_area("New content", height=150)
            submitted = st.form_submit_button(f"{action} file", type="primary", use_container_width=True)

        if submitted:
            try:
                if action == "Rename":
                    new_path = safe_path(value)
                    if new_path.exists():
                        st.warning("A file with this name already exists.")
                    else:
                        path.rename(new_path)
                        done(f"Renamed {choice} to {new_path.name}.")
                elif action == "Append":
                    with open(path, "a", encoding="utf-8") as fs:
                        fs.write("\n" + value)
                    done(f"Text added to {choice}.")
                else:
                    path.write_text(value, encoding="utf-8")
                    done(f"{choice} overwritten.")
            except (OSError, ValueError) as err:
                st.error(f"Could not update the file: {err}")

# DELETE
with delete_tab:
    if not files:
        st.info("No files to delete.")
    else:
        choice = st.selectbox("Choose a file", files, key="delete_file")
        confirm = st.checkbox(f"Yes, permanently delete {choice}", key=f"confirm_{choice}")
        if st.button("Delete file", type="primary", disabled=not confirm, use_container_width=True):
            try:
                (BASE_DIR / choice).unlink()
                done(f"{choice} deleted.")
            except OSError as err:
                st.error(f"Could not delete the file: {err}")

st.divider()
st.caption("Built with Python and Streamlit")
