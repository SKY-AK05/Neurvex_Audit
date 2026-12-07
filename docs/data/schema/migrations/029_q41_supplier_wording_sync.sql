-- Migration 029: P10-18 Q37 (field q41) Supplier Wording Synchronization
-- Idempotent update to form_questions. Preserves question id and score_mapping.

UPDATE form_questions
SET question_text = 'When selecting new suppliers and reviewing existing suppliers, we consider their commitment to inclusive practices, including neurodiversity where possible.',
    updated_at = NOW()
WHERE field_name = 'q41';
