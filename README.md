# Set Theory — Set Operations

A Set Theory Interactive Learning System built with a **Racket backend** and a **Python/Streamlit frontend**.

---

## Files

### backend1.scm — Racket Backend
Written in Racket. Handles all set theory computations and runs a TCP server on **Port 9999** to communicate with the frontend.

**Set Operations Implemented:**
- `member?` — checks if an element exists in a set
- `union` — returns all elements in A or B or both
- `intersection` — returns elements that are in both A and B
- `difference` — returns elements in A but not in B
- `complement` — returns elements in Universal Set U that are not in A
- `subset?` — checks if every element of A is also in B
- `cardinality` — returns the number of elements in a set

**How it works:**
The backend starts a TCP server that listens on Port 9999. When Python sends a command like `union|1,2,3|3,4,5`, Racket parses the command, runs the correct function, and sends back the result as a comma-separated string.

---

### frontend1.py — Python Frontend
Written in Python using the **Streamlit** library. Provides a web-based user interface where users can enter sets, click an operation button, and see the result.

**Libraries Used:**
- `streamlit` — builds the web UI
- `socket` — connects to the Racket backend via TCP

**How it works:**
The frontend sends commands to the Racket backend over a socket connection on Port 9999 and displays the result in a styled result box along with the mathematical definition of the operation.

---

## How to Run Locally

1. Install [DrRacket](https://racket-lang.org)
2. Install Python 3 and Streamlit:
   ```
   pip install streamlit
   ```
3. Open `backend1.scm` in DrRacket and click **Run**
4. Wait until the console shows: `Set Operations Server Ready — Listening on PORT 9999`
5. In a separate terminal, run:
   ```
   streamlit run frontend1.py
   ```
6. Open your browser at `http://localhost:8501`

---

## Communication Protocol

The two files communicate over TCP on Port 9999.

| Direction | Format |
|---|---|
| Python → Racket | `operation\|set1\|set2\n` |
| Racket → Python | `result string\n` |

**Example:**
- Request: `union|1,2,3,4|3,4,5,6`
- Response: `1,2,3,4,5,6`
