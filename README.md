# AI-Based Loan Reasoning System 🏦
**Project 4.1: AI-Based Legal/Financial Reasoning System**

This project is a logic-based expert system that determines loan eligibility using **First-Order Logic** and **Slot-Filler structures**. It bridges a Python user interface with a Prolog inference engine.

## 🧠 Key AI Concepts Applied

### 1. Logic Programming (Prolog)
The core "brain" of the system is written in **SWI-Prolog**. It uses rules and facts to derive conclusions. 
*   **Backward Chaining:** The system starts with the goal (Is the loan approved?) and works backward to see if the applicant's credit score, income, and debt meet the requirements.

### 2. Slot-Filler Structures
The Python interface handles the **Slot-Filler** architecture. 
*   **Slots:** The predefined categories like `Applicant Name`, `Credit Score`, and `Annual Income`.
*   **Fillers:** The specific values (data) entered by the user that "fill" these slots.

### 3. Explainable AI (XAI)
Unlike "Black Box" models, this system provides **logical transparency**. It doesn't just say "Approved" or "Denied"; it provides a human-readable reason based on the specific rules triggered in the Knowledge Base.

## 🛠 Technologies Used
- **Python 3.x**: For the Slot-Filler user interface.
- **SWI-Prolog**: For the Logic Programming engine.
- **PySwip**: The bridge library connecting Python and Prolog.

## 🚀 How to Run the Project
1. Install [SWI-Prolog](https://www.swi-prolog.org/).
2. Install the bridge library:
   ```bash
   pip install pyswip