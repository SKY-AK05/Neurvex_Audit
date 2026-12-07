-- Migration 028: NIWI Feedback Tracker Wording Synchronization
-- Synchronizes question text and options in form_questions with approved Feedback Tracker improvements:
-- P7-01: q17 (Section 3, Q13)
-- P7-03: q22 (Section 4, Q18)
-- P7-04: q24 (Section 4, Q20)
-- P8-01: q26 (Section 5, Q22)
-- P8-02: q27 (Section 5, Q23)
-- P8-04: q32 (Section 6, Q28)
-- P8-05: q33 (Section 6, Q29)
-- P8-06: q34 (Section 6, Q30)
-- P9-06: q37 (Section 7, Q33) allow_na flag
-- P9-07: q39 (Section 7, Q35)

-- P7-01: Section 3, Q13 (field q17)
UPDATE form_questions
SET question_text = 'Managers, HR, and people teams are equipped to explore, discuss, and implement workplace adjustments tailored to individual needs.',
    updated_at = NOW()
WHERE field_name = 'q17';

-- P7-03: Section 4, Q18 (field q22)
UPDATE form_questions
SET question_text = 'The physical workspace offers flexibility and choice in how and where employees work, including different workspace, seating and workstation options.',
    updated_at = NOW()
WHERE field_name = 'q22';

-- P7-04: Section 4, Q20 (field q24)
UPDATE form_questions
SET question_text = 'Physical workplace barriers are addressed while hybrid/remote work remains available where it meets role requirements and individual needs.',
    updated_at = NOW()
WHERE field_name = 'q24';

-- P8-01: Section 5, Q22 (field q26)
UPDATE form_questions
SET question_text = 'Managers provide regular, structured and balanced feedback, considering workplace barriers or unmet adjustment needs that may affect performance.',
    updated_at = NOW()
WHERE field_name = 'q26';

-- P8-02: Section 5, Q23 (field q27)
UPDATE form_questions
SET question_text = 'Employees have access to support suited to their individual needs (e.g., coaching, wellbeing resources, or specialist support where needed) to help them work effectively and build on their strengths.',
    updated_at = NOW()
WHERE field_name = 'q27';

-- P8-04: Section 6, Q28 (field q32)
UPDATE form_questions
SET question_text = 'Information is available in usable and accessible formats where needed (e.g., transcripts, captions, recordings), and accessibility features (e.g., screen reader compatibility, alt text, colour contrast) are actively supported and encouraged.',
    updated_at = NOW()
WHERE field_name = 'q32';

-- P8-05: Section 6, Q29 (field q33)
UPDATE form_questions
SET question_text = 'We use inclusive, respectful and non-stigmatising language when communicating about neurodiversity, recognising both individual strengths and the barriers or support needs people may experience.',
    updated_at = NOW()
WHERE field_name = 'q33';

-- P8-06: Section 6, Q30 (field q34)
UPDATE form_questions
SET question_text = 'Our organisation has structured mechanisms to collect, review and act on feedback from employees and external stakeholders on communication and accessibility, with clear ownership and follow-through.',
    updated_at = NOW()
WHERE field_name = 'q34';

-- P9-06: Section 7, Q33 (field q37) - Ensure allow_na is TRUE
UPDATE form_questions
SET allow_na = TRUE,
    updated_at = NOW()
WHERE field_name = 'q37';

-- P9-07: Section 7, Q35 (field q39)
UPDATE form_questions
SET question_text = 'We regularly assess the neuro-inclusivity of products and customer interactions with input from neurodivergent users (e.g., through feedback, audits or user testing) and make improvements based on what we learn.',
    updated_at = NOW()
WHERE field_name = 'q39';
