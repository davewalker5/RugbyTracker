"""Exclude Finals Weekend from Nations Championship league tables."""

from yoyo import step

step(
    """
    UPDATE competition_rulesets
    SET excluded_rounds = json_insert(excluded_rounds, '$[#]', 'final')
    WHERE identifier = 'nations_2026'
      AND NOT EXISTS (
          SELECT 1 FROM json_each(excluded_rounds) WHERE value = 'final'
      )
    """,
    """
    UPDATE competition_rulesets
    SET excluded_rounds = (
        SELECT json_group_array(value)
        FROM json_each(excluded_rounds)
        WHERE value != 'final'
    )
    WHERE identifier = 'nations_2026'
    """,
)
