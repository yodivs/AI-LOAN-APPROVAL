import os
from pyswip import Prolog

# 1. Setup Prolog Path
os.environ['PATH'] += r';C:\Program Files\swipl\bin'

def run_loan_system():
    prolog = Prolog()

    # 2. GET ABSOLUTE PATH (Crucial Fix)
    # This finds exactly where loan_logic.pl is on your hard drive
    base_dir = os.path.dirname(os.path.abspath(__file__))
    prolog_file = os.path.join(base_dir, "loan_logic.pl").replace("\\", "/")

    print(f"DEBUG: Attempting to load: {prolog_file}")
    
    # 3. CONSULT THE FILE
    prolog.consult(prolog_file)

    print("\n--- AI LOAN ADVISOR ---")
    name = input("Enter Applicant Name: ").strip().lower()
    score = int(input("Enter Credit Score: "))
    salary = int(input("Enter Annual Income: "))
    debt = int(input("Enter Total Debt: "))
    job = input("Employment (employed/unemployed): ").lower()

    # 4. FILL THE SLOTS
    prolog.assertz(f"credit_score({name}, {score})")
    prolog.assertz(f"income({name}, {salary})")
    prolog.assertz(f"existing_debt({name}, {debt})")
    prolog.assertz(f"employment_status({name}, {job})")

    # 5. LOGICAL INFERENCE
    print("\nProcessing Logical Reasoning...")
    
    try:
        # We query the rule we defined in Step 1
        result = list(prolog.query(f"eligible_for_loan({name})"))
        reason = list(prolog.query(f"explain_verdict({name}, Msg)"))

        print("="*30)
        if result:
            print(f"VERDICT: APPROVED")
        else:
            print(f"VERDICT: DENIED")

        if reason:
            m = reason[0]['Msg']
            if isinstance(m, bytes): m = m.decode('utf-8')
            print(f"REASON: {m}")
        print("="*30)

    except Exception as e:
        print(f"\nERROR: Prolog could not find the rules. {e}")

if __name__ == "__main__":
    run_loan_system()