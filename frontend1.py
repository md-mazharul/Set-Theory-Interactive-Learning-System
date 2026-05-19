

import os
import socket
import streamlit as st


# PAGE CONFIGURATION

st.set_page_config(
    page_title   = "Set Theory — Set Operations",
    page_icon    = "🔢",
    layout       = "wide",
    initial_sidebar_state = "collapsed"
)


# CUSTOM CSS STYLING

st.markdown("""
<style>
    /* main background */
    .stApp {
        background-color: #1e1e2e;
        color: #cdd6f4;
    }

    /* title */
    .main-title {
        font-size: 36px;
        font-weight: bold;
        color: #89b4fa;
        text-align: center;
        padding: 20px 0 5px 0;
    }

    /* subtitle */
    .sub-title {
        font-size: 14px;
        color: #6c7086;
        text-align: center;
        padding-bottom: 20px;
    }

    /* section headers */
    .section-header {
        font-size: 16px;
        font-weight: bold;
        color: #89b4fa;
        padding: 10px 0 5px 0;
        border-bottom: 1px solid #313244;
        margin-bottom: 15px;
    }

    /* result box */
    .result-box {
        background-color: #313244;
        border-radius: 10px;
        padding: 20px;
        font-family: monospace;
        font-size: 14px;
        color: #a6e3a1;
        white-space: pre-wrap;
        border: 1px solid #45475a;
        min-height: 200px;
    }

    /* definition box */
    .definition-box {
        background-color: #313244;
        border-radius: 10px;
        padding: 20px;
        font-size: 14px;
        color: #f9e2af;
        white-space: pre-wrap;
        border: 1px solid #45475a;
        min-height: 100px;
    }

    /* error box */
    .error-box {
        background-color: #313244;
        border-radius: 10px;
        padding: 20px;
        font-size: 14px;
        color: #f38ba8;
        white-space: pre-wrap;
        border: 1px solid #f38ba8;
    }

    /* input labels */
    .stTextInput label {
        color: #cdd6f4 !important;
        font-weight: bold;
    }

    /* input boxes */
    .stTextInput input {
        background-color: #45475a !important;
        color: #cdd6f4 !important;
        border: 1px solid #585b70 !important;
        border-radius: 6px !important;
    }

    /* buttons */
    .stButton button {
        width: 100%;
        height: 60px;
        font-weight: bold;
        border-radius: 8px;
        border: none;
        font-size: 14px;
    }

    /* card container */
    .input-card {
        background-color: #313244;
        border-radius: 10px;
        padding: 20px;
        margin-bottom: 20px;
        border: 1px solid #45475a;
    }

    /* hide streamlit default elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)


# SOCKET CONNECTION TO DRRACKET

def sendToRacket(command):
    """
    Sends a command string to DrRacket backend
    and returns the result string.
    """
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        host = os.getenv('RACKET_HOST', 'localhost')
        port = int(os.getenv('RACKET_PORT', '9999'))
        s.connect((host, port))
        s.sendall((command + '\n').encode())
        result = s.recv(4096).decode().strip()
        s.close()
        return result
    except ConnectionRefusedError:
        return "ERROR: DrRacket server not running!"
    except Exception as e:
        return f"ERROR: {str(e)}"


# HELPER FUNCTIONS

def parseSet(raw):
    """
    Converts a comma-separated string to a list of integers.
    Returns None if input is invalid.
    """
    try:
        return [int(x.strip()) for x in raw.strip().split(',')]
    except ValueError:
        return None


def formatSet(lst):
    """
    Formats a list as a set notation string.
    """
    if not lst:
        return "{ } — empty set"
    return "{" + ", ".join(str(x) for x in lst) + "}"


def formatResult(result):
    """
    Parses result string from DrRacket into a list.
    """
    if result == "empty":
        return []
    elif "ERROR" in result:
        return None
    else:
        return result.split(',')


def buildResultText(operation, formula, setA, setB, resultList):
    """
    Builds the formatted result text to display.
    """
    if resultList is None:
        return "ERROR: something went wrong"

    resultFmt = formatSet(resultList)
    aFmt      = formatSet(setA)
    bFmt      = formatSet(setB)

    return (
        f"Operation   : {operation}\n"
        f"Formula     : {formula}\n"
        f"─────────────────────────────────────────\n"
        f"Set A       : {aFmt}\n"
        f"Set B       : {bFmt}\n"
        f"─────────────────────────────────────────\n"
        f"Result      : {resultFmt}\n"
        f"Cardinality : |result| = {len(resultList)}\n"
    )


def main():

    #  TITLE 
    st.markdown(
        '<div class="main-title">🔢 Set Theory — Set Operations</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<div class="sub-title">Enter sets below and click any operation to compute</div>',
        unsafe_allow_html=True
    )

    # SERVER STATUS 
    status = sendToRacket("ping")
    if "ERROR" in status:
        st.markdown("""
        <div class="error-box">
        ⚠️  DrRacket server is NOT running!

        Please:
          1. Open DrRacket
          2. Open backend.rkt
          3. Click RUN
          4. Then refresh this page
        </div>
        """, unsafe_allow_html=True)
    else:
        st.success("✅ DrRacket server is connected!")


    # INPUT SECTION 
    st.markdown(
        '<div class="section-header">📥 INPUT SETS</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        setA_input = st.text_input(
            label       = "Set A",
            value       = "1,2,3,4",
            placeholder = "example: 1,2,3,4",
            help        = "Enter integers separated by commas"
        )

    with col2:
        setB_input = st.text_input(
            label       = "Set B",
            value       = "3,4,5,6",
            placeholder = "example: 3,4,5,6",
            help        = "Enter integers separated by commas"
        )

    with col3:
        setU_input = st.text_input(
            label       = "Universal Set U",
            value       = "1,2,3,4,5,6,7,8,9,10",
            placeholder = "example: 1,2,3,4,5,6,7,8,9,10",
            help        = "Used for Complement operation only"
        )

    # parse inputs
    A = parseSet(setA_input)
    B = parseSet(setB_input)
    U = parseSet(setU_input)

    # show input error if any
    if A is None:
        st.error("❌ Set A is invalid! Use integers separated by commas: 1,2,3,4")
    if B is None:
        st.error("❌ Set B is invalid! Use integers separated by commas: 3,4,5,6")
    if U is None:
        st.error("❌ Universal Set is invalid! Use integers separated by commas")


    # OPERATION BUTTONS 
    st.markdown(
        '<div class="section-header">⚙️ OPERATIONS</div>',
        unsafe_allow_html=True
    )

    btn1, btn2, btn3, btn4, btn5, btn6 = st.columns(6)

    result_text     = ""
    definition_text = ""

    # UNION
    with btn1:
        if st.button("A ∪ B\nUnion", use_container_width=True):
            if A and B:
                aStr   = ','.join(str(x) for x in A)
                bStr   = ','.join(str(x) for x in B)
                result = sendToRacket(f"union|{aStr}|{bStr}")
                st.session_state.result     = buildResultText(
                    "Union", "A ∪ B", A, B,
                    formatResult(result)
                )
                st.session_state.definition = (
                    "UNION (A ∪ B):\n"
                    "Contains ALL elements that are in A OR in B or in BOTH.\n"
                    "An element is in A ∪ B if it belongs to at least one of the sets."
                )

    # INTERSECTION 
    with btn2:
        if st.button("A ∩ B\nIntersection", use_container_width=True):
            if A and B:
                aStr   = ','.join(str(x) for x in A)
                bStr   = ','.join(str(x) for x in B)
                result = sendToRacket(f"intersection|{aStr}|{bStr}")
                st.session_state.result     = buildResultText(
                    "Intersection", "A ∩ B", A, B,
                    formatResult(result)
                )
                st.session_state.definition = (
                    "INTERSECTION (A ∩ B):\n"
                    "Contains elements that are in BOTH A AND B.\n"
                    "An element must belong to BOTH sets to be included."
                )

    # DIFFERENCE A-B 
    with btn3:
        if st.button("A - B\nDifference", use_container_width=True):
            if A and B:
                aStr   = ','.join(str(x) for x in A)
                bStr   = ','.join(str(x) for x in B)
                result = sendToRacket(f"difference|{aStr}|{bStr}")
                st.session_state.result     = buildResultText(
                    "Difference", "A - B", A, B,
                    formatResult(result)
                )
                st.session_state.definition = (
                    "DIFFERENCE (A - B):\n"
                    "Contains elements that are in A but NOT in B.\n"
                    "We remove from A any element that also appears in B."
                )

    # DIFFERENCE B-A 
    with btn4:
        if st.button("B - A\nDifference", use_container_width=True):
            if A and B:
                aStr   = ','.join(str(x) for x in A)
                bStr   = ','.join(str(x) for x in B)
                result = sendToRacket(f"difference|{bStr}|{aStr}")
                st.session_state.result     = buildResultText(
                    "Difference", "B - A", A, B,
                    formatResult(result)
                )
                st.session_state.definition = (
                    "DIFFERENCE (B - A):\n"
                    "Contains elements that are in B but NOT in A.\n"
                    "We remove from B any element that also appears in A."
                )

    # COMPLEMENT
    with btn5:
        if st.button("A′\nComplement", use_container_width=True):
            if A and U:
                aStr   = ','.join(str(x) for x in A)
                uStr   = ','.join(str(x) for x in U)
                result = sendToRacket(f"complement|{aStr}|{uStr}")
                st.session_state.result     = buildResultText(
                    "Complement", "A′ = U - A", A, U,
                    formatResult(result)
                )
                st.session_state.definition = (
                    "COMPLEMENT (A′):\n"
                    "Contains all elements in the Universal Set U that are NOT in A.\n"
                    "Everything outside of A within the universe."
                )

    # SUBSET
    with btn6:
        if st.button("A ⊆ B?\nSubset", use_container_width=True):
            if A and B:
                aStr   = ','.join(str(x) for x in A)
                bStr   = ','.join(str(x) for x in B)
                result = sendToRacket(f"subset|{aStr}|{bStr}")
                aFmt   = formatSet(A)
                bFmt   = formatSet(B)
                st.session_state.result = (
                    f"Operation   : Subset Check\n"
                    f"Formula     : A ⊆ B ?\n"
                    f"─────────────────────────────────────────\n"
                    f"Set A       : {aFmt}\n"
                    f"Set B       : {bFmt}\n"
                    f"─────────────────────────────────────────\n"
                    f"Is A ⊆ B ?  : {result}\n"
                )
                st.session_state.definition = (
                    "SUBSET (A ⊆ B):\n"
                    "A is a subset of B if EVERY element of A is also in B.\n"
                    "If even one element of A is missing from B, then A is NOT a subset."
                )


    # RESULT BOX
    st.markdown(
        '<div class="section-header">📊 RESULT</div>',
        unsafe_allow_html=True
    )

    # get result from session state
    # session_state keeps values between button clicks
    if "result" not in st.session_state:
        st.session_state.result = (
            "Welcome to Set Operations!\n\n"
            "  1. Enter your sets in the input boxes above\n"
            "  2. Click any operation button\n"
            "  3. See the result here\n\n"
            "Make sure DrRacket backend is running first!"
        )

    st.markdown(
        f'<div class="result-box">{st.session_state.result}</div>',
        unsafe_allow_html=True
    )


    # DEFINITION BOX
    st.markdown(
        '<div class="section-header">📖 DEFINITION</div>',
        unsafe_allow_html=True
    )

    if "definition" not in st.session_state:
        st.session_state.definition = (
            "Set Theory studies collections of objects called SETS.\n"
            "Each object in a set is called an ELEMENT.\n"
            "Sets are written using curly braces: {1, 2, 3, 4}"
        )

    st.markdown(
        f'<div class="definition-box">{st.session_state.definition}</div>',
        unsafe_allow_html=True
    )


    # FOOTER
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown(
        """
        <div style="text-align:center; color:#6c7086; font-size:12px;">
            Set Theory Learning Tool —
            DrRacket Backend + Streamlit Frontend
        </div>
        """,
        unsafe_allow_html=True
    )

if __name__ == "__main__":
    main()