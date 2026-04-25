% --- DATA SLOTS ---
:- dynamic credit_score/2.
:- dynamic income/2.
:- dynamic existing_debt/2.
:- dynamic employment_status/2.

% --- LOGIC RULES ---
% Rule 1: High Score
eligible_for_loan(Person) :-
    credit_score(Person, Score),
    Score >= 750.

% Rule 2: Low Debt Ratio
eligible_for_loan(Person) :-
    credit_score(Person, Score),
    Score >= 600,
    employment_status(Person, employed),
    income(Person, Salary),
    existing_debt(Person, Debt),
    Debt < (Salary * 0.4).

% --- EXPLANATIONS ---
explain_verdict(Person, "APPROVED: Excellent credit history.") :-
    credit_score(Person, Score),
    Score >= 750.

explain_verdict(Person, "APPROVED: Stable job and healthy debt-to-income ratio.") :-
    credit_score(Person, Score),
    Score >= 600, Score < 750,
    employment_status(Person, employed).

explain_verdict(Person, "DENIED: Credit score below 600 (High Risk).") :-
    credit_score(Person, Score),
    Score < 600.

explain_verdict(Person, "DENIED: Requirements for debt ratio or employment not met.") :-
    \+ eligible_for_loan(Person),
    \+ (credit_score(Person, Score), Score < 600).