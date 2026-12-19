
import streamlit as st
from pathlib import Path
import base64, html, re
from datetime import datetime

ROOT = Path(__file__).resolve().parent

st.set_page_config(
    page_title="Floosak 3andena",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="collapsed"
)

image = base64.b64encode(
    (ROOT / "assets/bank.webp").read_bytes()
).decode()

# ================= SESSION STATE =================

st.session_state.setdefault("history", [])

links = {
    "home": "Home",
    "studio": "Intent Studio",
    "routing": "Routing Map",
    "insights": "Model Insights",
    "history": "History"
}

page = st.query_params.get("page", "home")

if page not in links:
    page = "home"


def navigate(destination):
    st.query_params["page"] = destination


# ================= DESIGN =================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:ital,wght@0,500;0,700;1,500&display=swap');

.stApp {
    background: radial-gradient(
        ellipse at top right,
        #e7f5dc,
        #f9f2e4 58%,
        #ebd7be
    );
    color: #4a3a34;
    font-family: 'DM Sans', sans-serif;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 1400px;
    padding-top: 2rem;
}

h1,h2,h3 {
    font-family: 'Playfair Display',Georgia,serif!important;
    color: #4a3a34!important;
}

.brand {
    font-family: Georgia,serif;
    font-size: 24px;
    font-style: italic;
    color: #4a3a34;
}

.hero {
    min-height: 570px;
    border-radius: 36px;
    overflow: hidden;
    position: relative;
    background-size: cover;
    background-position: right center;
    box-shadow: 0 22px 60px #4a3a3440;
    display: flex;
    align-items: center;
    padding: 6%;
    animation: reveal .8s ease both;
}

.hero:before {
    content: '';
    position: absolute;
    inset: 0;
    background: linear-gradient(
        90deg,#171e1266 0%,#242d1c22 38%,transparent 65%
    );
}

.hero-copy {
    position: relative;
    color: #f9f2e4;
    max-width: 620px;
}

.hero-copy h1 {
    font-size: clamp(54px,8vw,110px);
    line-height: .95;
    color: #f9f2e4!important;
    letter-spacing: -5px;
    margin: 20px 0;
}

.hero-copy em {
    color: #cfe1b9;
    font-weight: 400;
}

.hero-copy p {
    font-size: 17px;
    max-width: 340px;
    color: #e7f5dc;
}

.orb {
    display: inline-block;
    color: #ebd7be!important;
    text-decoration: none!important;
    border: 1px solid #ebd7be;
    border-radius: 50%;
    line-height: .9;
    padding: 0 .06em;
    transition: all .35s;
    animation: pulse 2.5s infinite;
}

.orb:hover {
    background: #ebd7be;
    color: #4a3a34!important;
    transform: scale(1.16) rotate(-12deg);
}

.cta {
    display: inline-block;
    background: #cfe1b9;
    color: #344129!important;
    text-decoration: none!important;
    border-radius: 30px;
    padding: 14px 25px;
    margin-top: 20px;
    transition: all .3s;
}

.cta:hover {
    transform: translateX(8px);
    background: #f9f2e4;
}

.tile {
    padding: 25px;
    border: 1px solid #b6c99b;
    border-radius: 24px;
    background: #ffffff55;
    min-height: 145px;
    color: #4a3a34;
    animation: reveal .6s ease both;
    transition: transform .3s;
}

.tile:hover {
    transform: translateY(-5px);
}

.tile small {
    color: #728156;
    letter-spacing: 2px;
}

.tile strong {
    display: block;
    font-family: Georgia;
    font-size: clamp(20px,2.2vw,32px);
    margin: 10px 0;
    overflow-wrap: anywhere;
}

.eyebrow {
    letter-spacing: 4px;
    font-size: 11px;
    color: #728156;
    font-weight: bold;
}

.stButton button {
    background: #728156;
    color: #fff;
    border: 0;
    border-radius: 30px;
    padding: 12px 25px;
    transition: all .25s;
}

.stButton button:hover {
    background: #4a3a34;
    color: white;
    transform: translateY(-2px);
}

.st-key-navigation .stButton button {
    background: transparent;
    color: #4a3a34;
    padding: 10px 8px;
    white-space: nowrap;
}

.st-key-navigation .stButton button[kind="primary"] {
    background: #728156;
    color: white;
}

.st-key-navigation .stButton button:hover {
    background: #728156;
    color: white;
}

.stTextArea textarea {
    background: #fffdf6;
    color: #4a3a34;
    border-radius: 18px;
}

.stMarkdown,.stTextArea {
    animation: reveal .45s ease both;
}

@keyframes reveal {
    from {
        opacity: 0;
        transform: translateY(18px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes pulse {
    50% {
        box-shadow: 0 0 24px #cfe1b988;
    }
}

@media(prefers-reduced-motion:reduce) {
    * {
        animation: none!important;
        transition: none!important;
    }
}
</style>
""", unsafe_allow_html=True)


# ================= NAVIGATION =================

with st.container(key="navigation"):

    brand, *nav_cols = st.columns(
        [3, 1, 1.4, 1.3, 1.5, 1]
    )

    with brand:
        st.markdown(
            '<span class="brand">Floosak 3andena ✦</span>',
            unsafe_allow_html=True
        )

    for col, (key, label) in zip(nav_cols, links.items()):
        with col:
            st.button(
                label,
                key=f"nav_{key}",
                type="primary" if page == key else "secondary",
                use_container_width=True,
                on_click=navigate,
                args=(key,)
            )

st.write("")


# ================= LOAD MODEL =================

@st.cache_resource
def load_bundle():
    import joblib

    path = ROOT / "banking_intent_router.joblib"

    return joblib.load(path) if path.exists() else None


@st.cache_resource
def encoder(model, revision):
    from sentence_transformers import SentenceTransformer

    return SentenceTransformer(
        model,
        revision=revision,
        device="cpu",
        trust_remote_code=False,
        model_kwargs={"use_safetensors": True}
    )


# ================= PREDICTION =================

def predict(text, b):

    cfg = b["configuration"]
    text = " ".join(text.split())

    if (
        not text
        or len(text) > cfg["maximum_query_characters"]
        or not re.search("[A-Za-z]", text)
    ):
        raise ValueError(
            "Enter a readable English banking question "
            "within the length limit."
        )

    if re.search(
        cfg["sensitive_input_pattern"],
        text,
        cfg["sensitive_input_pattern_flags"]
    ):
        raise ValueError(
            "Remove private credentials and identifiers."
        )

    if b["tfidf_vectorizer"] is not None:

        from nltk.tokenize import word_tokenize
        from nltk.stem import WordNetLemmatizer

        t = text.lower().replace("’", "'")

        replacements = [
            (r"\bcan't\b", "can not"),
            (r"\bwon't\b", "will not"),
            (r"\bshan't\b", "shall not"),
            (r"\bcannot\b", "can not"),
            (r"n't\b", " not"),
            (r"'re\b", " are"),
            (r"'ve\b", " have"),
            (r"'ll\b", " will"),
            (r"\bi'm\b", "i am")
        ]

        for a, c in replacements:
            t = re.sub(a, c, t)

        t = re.sub(r"[^\w\s.]|_", " ", t)
        t = re.sub(r"(?<!\d)\.|\.(?!\d)", " ", t)

        stop = set(cfg["stop_words"])
        lem = WordNetLemmatizer()

        t = " ".join(
            lem.lemmatize(w)
            for w in word_tokenize(
                " ".join(t.split()),
                preserve_line=True
            )
            if w not in stop
        )

        if not t:
            raise ValueError("No usable words remain.")

        x = b["tfidf_vectorizer"].transform([t])

    else:

        enc = encoder(
            b["transformer_model_id"],
            b["transformer_revision"]
        )

        token_length = enc.tokenizer(
            [text],
            truncation=False,
            return_length=True
        )["length"][0]

        if token_length > enc.max_seq_length:
            raise ValueError(
                "Shorten the query for manual review."
            )

        x = enc.encode(
            [text],
            **cfg["encoding_options"]
        )

    p = b["classifier"].predict_proba(x)[0]

    i = int(p.argmax())

    intent = str(b["classifier"].classes_[i])

    prob = float(p[i])

    accepted = prob > b["confidence_threshold"]

    return {
        "Intent": intent,
        "Probability": prob,
        "Department": (
            b["intent_to_department"][intent]
            if accepted
            else "Manual Review Required"
        ),
        "Status": (
            "Routed"
            if accepted
            else "Manual Review Required"
        )
    }


# ================= UI COMPONENTS =================

def tile(label, value, note):

    st.markdown(
        f'<div class="tile">'
        f'<small>{html.escape(label)}</small>'
        f'<strong>{html.escape(str(value))}</strong>'
        f'{html.escape(note)}</div>',
        unsafe_allow_html=True
    )


# ================= HOME =================

if page == "home":

    st.markdown(f"""
    <div class="hero"
         style="background-image:url(data:image/webp;base64,{image})">

        <div class="hero-copy">

            <span style="letter-spacing:4px;font-size:11px">
                THE ART OF BANKING INTELLIGENCE
            </span>

            <h1>
                Flo<a class="orb"
                href="?page=studio"
                target="_self"
                aria-label="Open Intent Studio">o</a>sak<br>
                <em>3andena.</em>
            </h1>

            <p>
                Every message matters.
                Understand customer intent and guide requests
                to the right banking team.
            </p>

            <a class="cta"
               href="?page=studio"
               target="_self">
                Explore the experience ↗
            </a>

            <p style="font-size:12px">
                Tap the glowing O to begin.
            </p>

        </div>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    a, b, c = st.columns(3)

    with a:
        tile(
            "01 / UNDERSTAND",
            "Intent",
            "Natural language classification"
        )

    with b:
        tile(
            "02 / CONNECT",
            "Routing",
            "Department suggestions"
        )

    with c:
        tile(
            "03 / REVIEW",
            "Insights",
            "Model evaluation"
        )


# ================= WORKSPACE =================

else:

    try:
        bundle = load_bundle()

    except Exception as e:
        bundle = None
        st.error("Model could not be loaded: " + str(e))

    st.markdown(
        '<div class="eyebrow">'
        'FLOOSAK / INTELLIGENCE WORKSPACE'
        '</div>',
        unsafe_allow_html=True
    )


    # ================= INTENT STUDIO =================

    if page == "studio":

        st.title("Understand the message.")

        st.caption(
            "English banking queries only. "
            "Do not enter credentials or personal identifiers."
        )

        text = st.text_area(
            "Customer message",
            placeholder="My bank card has not arrived yet.",
            height=160,
            max_chars=1000
        )

        if st.button(
            "Analyze message ↗",
            type="primary"
        ):

            if not text.strip():

                st.warning("Enter a customer message.")

            elif bundle is None:

                st.warning("Model offline.")

            else:

                try:

                    with st.spinner(
                        "Understanding your message…"
                    ):
                        result = predict(text, bundle)

                    record = {
                        "Time": datetime.now().strftime("%H:%M:%S"),
                        **result
                    }

                    st.session_state["history"] = [
                        *st.session_state["history"],
                        record
                    ]

                    st.session_state["last"] = result

                except Exception as e:

                    st.session_state.pop("last", None)
                    st.error(str(e))

        if "last" in st.session_state:

            r = st.session_state["last"]

            st.caption("Last successful analysis")

            a, b, c = st.columns(3)

            with a:
                tile(
                    "INTENT",
                    r["Intent"],
                    "Model prediction"
                )

            with b:
                tile(
                    "PROBABILITY",
                    f"{r['Probability']:.1%}",
                    "Not calibrated certainty"
                )

            with c:
                tile(
                    "DEPARTMENT",
                    r["Department"],
                    r["Status"]
                )

            st.progress(r["Probability"])


    # ================= ROUTING MAP =================

    elif page == "routing":

        st.title("The right destination.")

        if bundle:

            routing_data = [
                {
                    "Intent": k,
                    "Department": v
                }
                for k, v in
                bundle["intent_to_department"].items()
            ]

            a, b = st.columns(2)

            with a:
                tile(
                    "BANKING INTENTS",
                    len(routing_data),
                    "Supported customer intents"
                )

            with b:
                tile(
                    "DEPARTMENTS",
                    len(set(
                        bundle["intent_to_department"].values()
                    )),
                    "Banking support departments"
                )

            st.write("")

            st.dataframe(
                routing_data,
                use_container_width=True,
                hide_index=True
            )

        else:

            st.info("Routing map is unavailable.")


    # ================= MODEL INSIGHTS =================

    elif page == "insights":

        st.title("Intelligence, measured.")

        if bundle:

            st.write(
                "Selected model:",
                bundle["selected_model_type"]
            )

            a, b, c = st.columns(3)

            with a:
                tile(
                    "MINILM VALIDATION ACCURACY",
                    "91.08%",
                    "MiniLM + Logistic Regression"
                )

            with b:
                tile(
                    "BASELINE VALIDATION ACCURACY",
                    "86.91%",
                    "TF-IDF Baseline"
                )

            with c:
                tile(
                    "ROUTING THRESHOLD",
                    f"{bundle['confidence_threshold']:.1%}",
                    "Minimum routing confidence"
                )

            st.write("")

            st.subheader("Model Comparison")

            import pandas as pd

            comparison = pd.DataFrame({
                "Model": [
                    "TF-IDF Baseline",
                    "MiniLM + Logistic Regression"
                ],
                "Validation Accuracy (%)": [
                    86.91,
                    91.08
                ]
            })

            st.bar_chart(
                comparison.set_index("Model"),
                color="#728156"
            )

            st.dataframe(
                comparison,
                use_container_width=True,
                hide_index=True
            )

            st.caption(
                "Validation accuracy values are taken "
                "from the original project notebook."
            )

            st.caption(
                "Source: banking_support_intent_router.ipynb"
            )

        else:

            st.info("Model information is unavailable.")


    # ================= HISTORY =================

    elif page == "history":

        st.title("Session history.")

        st.caption(
            "Successful analyses only; "
            "raw customer messages are not stored."
        )

        history = st.session_state["history"]

        total = len(history)

        routed = sum(
            row["Status"] == "Routed"
            for row in history
        )

        manual = total - routed

        a, b, c = st.columns(3)

        with a:
            tile(
                "TOTAL ANALYSES",
                total,
                "Current session"
            )

        with b:
            tile(
                "ROUTED",
                routed,
                "Department assigned"
            )

        with c:
            tile(
                "MANUAL REVIEW",
                manual,
                "Human review required"
            )

        st.write("")

        if history:

            import pandas as pd

            history_df = pd.DataFrame(
                list(reversed(history))
            )

            history_df["Probability"] = (
                history_df["Probability"]
                .map(lambda p: f"{p:.1%}")
            )

            st.dataframe(
                history_df,
                use_container_width=True,
                hide_index=True
            )

            st.download_button(
                "Download history",
                data=history_df.to_csv(index=False),
                file_name="floosak_history.csv",
                mime="text/csv"
            )

        else:

            st.info(
                "No successful analyses in this session."
            )

        if st.button("Clear history"):

            st.session_state["history"] = []

            st.session_state.pop("last", None)

            st.rerun()
