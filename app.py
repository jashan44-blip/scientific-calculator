import streamlit as st
import math

# Page config
st.set_page_config(page_title="Calculator", page_icon="🔥")

#  UI 
st.markdown("""
<style>

/* Background */
html, body, [data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #020617, #0f172a);
}

/* Container */
.block-container {
    max-width: 420px;
    margin: auto;
    padding-top: 30px;
}

/* Glass card */
.main {
    background: rgba(255,255,255,0.05);
    backdrop-filter: blur(20px);
    border-radius: 25px;
    padding: 20px;
    box-shadow: 0 10px 40px rgba(0,0,0,0.6);
}

/* Display */
input {
    text-align: right !important;
    font-size: 28px !important;
    border-radius: 15px !important;
    background: #020617 !important;
    color: white !important;
}

/* Buttons */
div.stButton > button {
    width: 100%;
    height: 60px;
    border-radius: 15px;
    border: 1px solid #1f2937;
    font-size: 18px;
    font-weight: bold;
    background: rgba(255,255,255,0.05);
    color: white;
    transition: all 0.15s ease;
}

/* Hover */
div.stButton > button:hover {
    background: rgba(255,255,255,0.15);
    box-shadow: 0 0 10px rgba(255,255,255,0.1);
}

/* Click animation */
div.stButton > button:active {
    transform: scale(0.9);
}

/* Operator buttons */
div.stButton > button:contains("+"),
div.stButton > button:contains("-"),
div.stButton > button:contains("*"),
div.stButton > button:contains("/") {
    background: linear-gradient(135deg,#ff7a18,#ffb347) !important;
    color: black !important;
}

/* Equal button */
div.stButton > button:contains("=") {
    background: linear-gradient(135deg,#00c6ff,#0072ff) !important;
}

/* Clear button */
div.stButton > button:contains("Clear") {
    background: #ff4d4d !important;
}

</style>
""", unsafe_allow_html=True)

#  LOGIC (UNCHANGED) 

if "expr" not in st.session_state:
    st.session_state.expr = ""

def add(val):
    st.session_state.expr += str(val)

def clear():
    st.session_state.expr = ""

def calculate():
    try:
        expression = st.session_state.expr
        
        expression = expression.replace("π", str(math.pi))
        expression = expression.replace("e", str(math.e))
        expression = expression.replace("^", "**")

        result = eval(expression, {"__builtins__": None}, {
            "sin": math.sin,
            "cos": math.cos,
            "tan": math.tan,
            "log": math.log10,
            "ln": math.log,
            "sqrt": math.sqrt,
            "fact": math.factorial
        })

        st.session_state.expr = str(result)

    except:
        st.session_state.expr = "Error"

# ── UI START 
st.markdown('<div class="main">', unsafe_allow_html=True)

st.title("🧮 Scientific Calculator")

st.text_input("Display", value=st.session_state.expr, disabled=True)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.button("7", on_click=add, args=("7",))
    st.button("4", on_click=add, args=("4",))
    st.button("1", on_click=add, args=("1",))
    st.button("0", on_click=add, args=("0",))

with col2:
    st.button("8", on_click=add, args=("8",))
    st.button("5", on_click=add, args=("5",))
    st.button("2", on_click=add, args=("2",))
    st.button(".", on_click=add, args=(".",))

with col3:
    st.button("9", on_click=add, args=("9",))
    st.button("6", on_click=add, args=("6",))
    st.button("3", on_click=add, args=("3",))
    st.button("+", on_click=add, args=("+",))

with col4:
    st.button("/", on_click=add, args=("/",))
    st.button("*", on_click=add, args=("*",))
    st.button("-", on_click=add, args=("-",))
    st.button("=", on_click=calculate)

st.markdown("### Scientific")

col5, col6, col7, col8 = st.columns(4)

with col5:
    st.button("sin", on_click=add, args=("sin(",))
    st.button("cos", on_click=add, args=("cos(",))

with col6:
    st.button("tan", on_click=add, args=("tan(",))
    st.button("log", on_click=add, args=("log(",))

with col7:
    st.button("ln", on_click=add, args=("ln(",))
    st.button("√", on_click=add, args=("sqrt(",))

with col8:
    st.button("π", on_click=add, args=("π",))
    st.button("e", on_click=add, args=("e",))

st.markdown("### Advanced")

col9, col10, col11, col12 = st.columns(4)

with col9:
    st.button("^", on_click=add, args=("^",))
    st.button("x²", on_click=add, args=("**2",))

with col10:
    st.button("x³", on_click=add, args=("**3",))
    st.button("1/x", on_click=add, args=("1/(",))

with col11:
    st.button("fact", on_click=add, args=("fact(",))
    st.button("(", on_click=add, args=("(",))

with col12:
    st.button(")", on_click=add, args=(")",))
    st.button("Clear", on_click=clear)

st.markdown('</div>', unsafe_allow_html=True)