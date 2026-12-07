"""
scoring.py — NeuroMark Audit scoring logic
"""

import html as html_module
import logging

logger = logging.getLogger(__name__)
import math
import json
import os
import urllib.parse
from datetime import datetime, timezone, timedelta
import psycopg2.extras

from app.services.settings_service import get_settings

IST = timezone(timedelta(hours=5, minutes=30))

DIMENSION_COMMENTARY = {
    "lc": {
        "low": "Your leadership has yet to prioritize neuro-inclusion. Initiating sponsor education and drafting basic DEI policy statements is highly recommended.",
        "med": "Early culture changes are visible under committed leaders. Establish structured metrics and encourage senior sponsors to serve as public role models.",
        "high": "Inclusion is deeply embedded in your culture and values. Maintain this maturity by scaling audit tracking and mentoring other sector peers."
    },
    "ro": {
        "low": "Job design and recruitment screening pose major neurodivergent barriers. Standardize basic interview adjustments and share questions in advance.",
        "med": "Hiring processes offer minor flexibilities but need consistency. Train recruitment staff on neuroinclusive interview models.",
        "high": "Highly tailored talent acquisition pipelines attract diverse profiles. Scale strengths-based hiring strategies across all business units."
    },
    "we": {
        "low": "Employees face high hurdles securing work adjustments. Formalize request frameworks and equip managers to handle cases without bias.",
        "med": "Reasonable adjustments are available but inconsistently applied. Focus on manager capability training and feedback capture.",
        "high": "Flexible adjustments are fully normalized and proactive. Regularly audit tool options and adjust processes to secure productivity."
    },
    "be": {
        "low": "Your physical space induces significant sensory load. Conduct workspace sensory audits and establish a designated quiet zone.",
        "med": "Some quiet corners and adjustable lights exist. Introduce structured wayfinding and sensory training for space planners.",
        "high": "Sensory accessibility guides all office space decisions. Maintain active feedback networks with neurodivergent employees."
    },
    "tm": {
        "low": "Appraisal patterns heavily restrict neurodivergent career paths. Standardize strengths-based review targets for all departments.",
        "med": "Performance metrics are flexible but lack developmental backing. Introduce structured mentorship programs.",
        "high": "Promotions and careers center around individual team strengths. Regularly track retention data to secure equal growth opportunity."
    },
    "ca": {
        "low": "Corporate messaging is filled with complex jargon. Mandate plain language standards and multi-format communications.",
        "med": "Some emails use simple layouts, but agendas are rarely shared. Ensure digital tools are tested for user accessibility.",
        "high": "All channels strictly employ clear, accessible communications. Keep reviewing new software tools against accessibility guidelines."
    },
    "pc": {
        "low": "Client channels create accessibility friction. Initiate co-design sessions to remove sensory or navigation difficulties.",
        "med": "Minor digital adaptations have resolved simple user issues. Focus on customer service training to handle customer adjustments.",
        "high": "Products are designed with complete neuroinclusive focus. Maintain this standard by engaging active product testing groups."
    },
    "sp": {
        "low": "Supplier choices fail to capture DEI alignments. Insert simple neurodiversity commitment criteria in your standard RFP process.",
        "med": "Supplier reviews show early neuroinclusive trends. Formally integrate these audits in vendor review meetings.",
        "high": "Your supply chain amplifies strong neuroinclusive practices. Highlight these supplier partnerships to set sector examples."
    }
}

def get_maturity_level(score: int) -> str:
    if score <= 6:
        return "Level 1 — Foundational"
    elif score <= 14:
        return "Level 2 — Early Progress"
    else:
        return "Level 3 — Developing"

OVERALL_SYNOPSIS = [
    "Your organisation is at the start of its neuro-inclusion journey. "
    "There is significant opportunity to build awareness, remove barriers, and create a more inclusive environment. "
    "We recommend beginning with leadership education and a structured inclusion plan. "
    "Orchvate is here to support you every step of the way.",

    "Your organisation has made meaningful early progress on neuro-inclusion. "
    "There are pockets of good practice, but consistency and embedding are the next steps. "
    "With focused effort across the key areas, you can build a genuinely inclusive culture. "
    "Orchvate can help you prioritise and accelerate your progress.",

    "Your organisation is developing a strong foundation for neuro-inclusion. "
    "You are ahead of many organisations and have much to be proud of. "
    "The focus now is on embedding, measuring impact, and continuing to improve. "
    "Orchvate can support you in reaching and sustaining best practice.",
]

def score_section(data: dict, section_key: str, questions: list) -> tuple[float, int, int]:
    n_total = len(questions)
    # Exclude questions answered with NA
    applicable_questions = [q for q in questions if data.get(q["field_name"], "") not in ("NA", "N/A")]
    n_applicable = len(applicable_questions)

    if n_applicable == 0:
        return 0, 0, 0

    raw_score = 0
    max_applicable = 0
    max_total = 0
    not_sure_count = 0

    for q in questions:
        # Determine max score for this question based on its score_mapping
        q_max = max(q["score_mapping"].values()) if q["score_mapping"] else 4
        max_total += q_max

        ans = data.get(q["field_name"], "")
        if ans not in ("NA", "N/A"):
            if ans == "Not Sure":
                not_sure_count += 1
            raw_score += q["score_mapping"].get(ans, 0)
            max_applicable += q_max

    if n_applicable == n_total:
        return raw_score, not_sure_count, n_applicable

    if max_applicable == 0:
        return 0, not_sure_count, n_applicable

    # Rescale
    return round((raw_score / max_applicable) * max_total, 2), not_sure_count, n_applicable


DEFAULT_STANDARD_SECTIONS = [
    {"section": {"section_code": "lc", "title": "Leadership & Culture", "gating_field": None},
     "questions": [{"field_name": f"q{i}", "score_mapping": {"Yes": 4, "Partially": 2, "No": 0, "Not Sure": 0}} for i in range(5, 10)]},
    {"section": {"section_code": "ro", "title": "Recruitment & Onboarding", "gating_field": None},
     "questions": [{"field_name": f"q{i}", "score_mapping": {"Yes": 4, "Partially": 2, "No": 0, "Not Sure": 0}} for i in range(10, 15)]},
    {"section": {"section_code": "we", "title": "Work Environment", "gating_field": None},
     "questions": [{"field_name": f"q{i}", "score_mapping": {"Yes": 4, "Partially": 2, "No": 0, "Not Sure": 0}} for i in range(15, 20)]},
    {"section": {"section_code": "be", "title": "Built Environment", "gating_field": "has_physical_workspace"},
     "questions": [{"field_name": f"q{i}", "score_mapping": {"Yes": 4, "Partially": 2, "No": 0, "Not Sure": 0}} for i in range(20, 25)]},
    {"section": {"section_code": "tm", "title": "Talent Management", "gating_field": None},
     "questions": [{"field_name": f"q{i}", "score_mapping": {"Yes": 4, "Partially": 2, "No": 0, "Not Sure": 0}} for i in range(25, 30)]},
    {"section": {"section_code": "ca", "title": "Communication & Accessibility", "gating_field": None},
     "questions": [{"field_name": f"q{i}", "score_mapping": {"Yes": 4, "Partially": 2, "No": 0, "Not Sure": 0}} for i in range(30, 35)]},
    {"section": {"section_code": "pc", "title": "Products & Customer Service", "gating_field": None},
     "questions": [{"field_name": f"q{i}", "score_mapping": {"Yes": 4, "Partially": 2, "No": 0, "Not Sure": 0}} for i in range(35, 40)]},
    {"section": {"section_code": "sp", "title": "Supply Chain & Procurement", "gating_field": "has_suppliers"},
     "questions": [{"field_name": f"q{i}", "score_mapping": {"Yes": 4, "Partially": 2, "No": 0, "Not Sure": 0}} for i in range(40, 45)]},
]

import time
import threading

_cached_form_sections = None
_cached_form_sections_time = 0.0
_cache_lock = threading.Lock()
_SECTIONS_CACHE_TTL = 300.0  # 5 minutes


def get_form_sections_metadata(conn=None) -> tuple[list, int]:
    """
    Retrieve form sections and threshold with TTL caching and stale-while-revalidate protection.
    Uses a single SQL query with LEFT JOIN and json_agg to eliminate N+1 round trips.
    If called with conn=None when cache expires, borrows a pooled DB connection.
    If DB is temporarily unreachable, retains existing cached sections rather than
    downgrading to default standard questions.
    """
    global _cached_form_sections, _cached_form_sections_time
    now = time.time()
    if _cached_form_sections is not None and (now - _cached_form_sections_time) < _SECTIONS_CACHE_TTL:
        return _cached_form_sections

    with _cache_lock:
        # Double-check inside lock
        now = time.time()
        if _cached_form_sections is not None and (now - _cached_form_sections_time) < _SECTIONS_CACHE_TTL:
            return _cached_form_sections

        threshold = 50
        sections = []
        owned_conn = None
        active_conn = conn

        if active_conn is None:
            try:
                from app.core.database import get_conn
                owned_conn = get_conn()
                active_conn = owned_conn
            except Exception as conn_err:
                logger.warning("Could not borrow connection for form metadata refresh: %s", conn_err)
                active_conn = None

        if active_conn is not None:
            try:
                with active_conn.cursor() as cur:
                    cur.execute("""
                        SELECT 
                            s.id, s.section_code, s.title, s.icon, s.summary, s.why_it_matters, s.tip, 
                            s.gating_question, s.gating_field, s.order_index,
                            COALESCE(
                                json_agg(
                                    json_build_object(
                                        'id', q.id,
                                        'section_id', q.section_id,
                                        'field_name', q.field_name,
                                        'short_title', q.short_title,
                                        'question_text', q.question_text,
                                        'order_index', q.order_index,
                                        'score_mapping', q.score_mapping,
                                        'depends_on_field', q.depends_on_field,
                                        'depends_on_value', q.depends_on_value
                                    ) ORDER BY q.order_index ASC
                                ) FILTER (WHERE q.id IS NOT NULL),
                                '[]'::json
                            ) AS questions,
                            COALESCE((SELECT low_visibility_threshold FROM app_settings WHERE id = 1), 50) AS threshold
                        FROM form_sections s
                        LEFT JOIN form_questions q ON s.id = q.section_id
                        GROUP BY s.id
                        ORDER BY s.order_index ASC;
                    """)
                    rows = cur.fetchall()
                    for r in rows:
                        sec_dict = {
                            "id": r[0], "section_code": r[1], "title": r[2], "icon": r[3],
                            "summary": r[4], "why_it_matters": r[5], "tip": r[6],
                            "gating_question": r[7], "gating_field": r[8], "order_index": r[9]
                        }
                        q_data = r[10] if isinstance(r[10], list) else json.loads(r[10])
                        sections.append({"section": sec_dict, "questions": q_data})
                        threshold = int(r[11]) if r[11] is not None else 50
            except Exception as fetch_err:
                logger.warning("Error fetching form sections from database: %s", fetch_err)
                sections = []
            finally:
                if owned_conn is not None:
                    try:
                        owned_conn.close()
                    except Exception:
                        pass

        # Stale-while-revalidate protection:
        if not sections:
            if _cached_form_sections is not None:
                logger.warning("DB query yielded no sections; retaining previously cached form sections")
                return _cached_form_sections
            sections = DEFAULT_STANDARD_SECTIONS

        _cached_form_sections = (sections, threshold)
        _cached_form_sections_time = now
        return _cached_form_sections


def calculate_scores_pure(data: dict, sections: list = None, threshold: int = 50) -> dict:
    """
    Pure, deterministic scoring engine (CALC-001 through CALC-006).
    Performs zero database queries and zero network operations.
    """
    if not sections:
        sections = DEFAULT_STANDARD_SECTIONS

    result = {}
    section_scores = []
    dimension_scores = {}
    low_visibility_sections = []

    for s_info in sections:
        sec = s_info["section"]
        qs = s_info["questions"]
        key = sec["section_code"]
        label = sec["title"]

        # Check gating
        gating_field = sec.get("gating_field")
        if gating_field and data.get(gating_field) == "No":
            result[f"{key}_score"] = "NA"
            result[f"{key}_level"] = "Not applicable"
            dimension_scores[key] = "NA"
            section_scores.append((key, label, "NA", "Not applicable", False))
            continue

        score, not_sure_count, n_applicable = score_section(data, key, qs)
        level = get_maturity_level(score)

        is_low_visibility = False
        if n_applicable > 0 and not_sure_count >= (n_applicable * threshold / 100.0):
            is_low_visibility = True
            low_visibility_sections.append(key)

        result[f"{key}_score"] = score
        result[f"{key}_level"] = level
        dimension_scores[key] = score
        section_scores.append((key, label, score, level, is_low_visibility))

    valid_scores = [s[2] for s in section_scores if s[2] != "NA"]
    overall_avg = round(sum(valid_scores) / len(valid_scores), 2) if valid_scores else 0
    overall_level = get_maturity_level(round(overall_avg))
    result["overall_avg"] = overall_avg
    result["overall_level"] = overall_level
    result["dimension_scores"] = dimension_scores
    result["low_visibility_sections"] = low_visibility_sections
    result["_section_scores"] = section_scores
    return result


def calculate_scores(data: dict, conn=None) -> dict:
    """
    Main scoring function. Preserves backwards-compatibility by compiling
    email_body on demand for legacy callers.
    """
    sections, threshold = get_form_sections_metadata(conn)
    result = calculate_scores_pure(data, sections=sections, threshold=threshold)

    result["email_body"] = build_email(
        name=data.get("name", ""),
        designation=data.get("designation", "") or data.get("role", ""),
        company_name=data.get("company_name", ""),
        contact_number=data.get("contact_number", ""),
        section_scores=result.get("_section_scores", []),
        overall_avg=result["overall_avg"],
        overall_level=result["overall_level"],
    )

    return result


def _e(text: str) -> str:
    return html_module.escape(str(text))

def build_email(name: str, designation: str, company_name: str, contact_number: str, section_scores: list,
                overall_avg: float, overall_level: str) -> str:
    # Build email remains structurally the same
    frontend_url = os.environ.get("FRONTEND_URL", "https://niwi.orchvate.in").rstrip("/")
    booking_url  = f"{frontend_url}/book-a-call"
    level_index = {"Level 1 — Foundational": 0, "Level 2 — Early Progress": 1, "Level 3 — Developing": 2}

    level_parts = overall_level.split(" — ")
    if len(level_parts) < 2:
        level_parts = overall_level.split(" - ")
    level_desc_str = level_parts[1].strip() if len(level_parts) >= 2 else "Early Progress"

    if overall_avg <= 6:
        active_level = 1
    elif overall_avg <= 14:
        active_level = 2
    else:
        active_level = 3

    overall_avg_display = f"{overall_avg:g}"
    dash = round((overall_avg / 20.0) * 226.2, 1)
    synopsis = OVERALL_SYNOPSIS[level_index.get(overall_level, 0)]
    month_year = datetime.now(IST).strftime("%B %Y")

    valid_sections = [s for s in section_scores if s[2] != "NA"]
    levels_set = {s[3] for s in valid_sections}
    if len(levels_set) == 1:
        common_level_parts = list(levels_set)[0].split(" — ")
        if len(common_level_parts) < 2:
            common_level_parts = list(levels_set)[0].split(" - ")
        common_lvl_num = common_level_parts[0].replace("Level ", "").strip()
        domains_subtitle = f"All at Level {common_lvl_num}"
    else:
        domains_subtitle = f"{len(valid_sections)} domains assessed"

    labels = []
    scores = []
    for s in section_scores:
        if s[2] != "NA":
            labels.append(s[1].replace(" & ", " &amp; "))
            scores.append(s[2])

    chart_config = {
        "type": "radar",
        "data": {
            "labels": labels,
            "datasets": [{
                "label": "Score",
                "data": scores,
                "backgroundColor": "rgba(127, 119, 221, 0.15)",
                "borderColor": "#7F77DD",
                "pointBackgroundColor": "#7F77DD",
                "pointBorderColor": "#fff",
                "pointRadius": 4,
                "borderWidth": 2
            }]
        },
        "options": {
            "scale": {
                "ticks": {"beginAtZero": True, "max": 20, "stepSize": 5, "display": False},
                "pointLabels": {"fontSize": 11, "fontColor": "#555", "fontFamily": "sans-serif"}
            },
            "legend": {"display": False}
        }
    }
    encoded_config = urllib.parse.quote(json.dumps(chart_config))
    quickchart_url = f"https://quickchart.io/chart?w=500&h=340&v=2&c={encoded_config}"

    fill_pct = int((overall_avg / 20.0) * 100)
    empty_pct = 100 - fill_pct
    if fill_pct == 100:
        overall_progress_tds = '<td width="100%" height="5" style="background:#7F77DD;border-radius:3px;font-size:0;">&nbsp;</td>'
    elif fill_pct == 0:
        overall_progress_tds = '<td width="100%" height="5" style="background:#E0DDD8;border-radius:3px;font-size:0;">&nbsp;</td>'
    else:
        overall_progress_tds = (
            f'<td width="{fill_pct}%" height="5" style="background:#7F77DD;border-radius:3px 0 0 3px;font-size:0;">&nbsp;</td>'
            f'<td width="{empty_pct}%" height="5" style="background:#E0DDD8;border-radius:0 3px 3px 0;font-size:0;">&nbsp;</td>'
        )

    segment_cards = []
    for key, label, score, level, is_low_visibility in section_scores:
        if score == "NA":
            segment_cards.append(f"""
    <!-- SEGMENT: {label} -->
    <tr><td style="background:#FFFFFF;padding:0 40px 12px;">
      <table width="100%" cellpadding="0" cellspacing="0" role="presentation" style="background:#F9F8FF;border-radius:10px;overflow:hidden;border:1px solid #E2DDD4;">
        <tr>
          <td style="padding:14px 16px;">
            <table width="100%" cellpadding="0" cellspacing="0" role="presentation">
              <tr>
                <td>
                  <span style="display:inline-block;background:#F4F2F0;color:#888;font-family:\\'DM Sans\\',Arial,sans-serif;font-size:10px;font-weight:700;padding:2px 6px;border-radius:4px;text-transform:uppercase;margin-bottom:6px;">Not Applicable</span>
                  <p style="margin:0 0 2px;font-family:\\'DM Sans\\',Arial,sans-serif;font-size:13px;font-weight:600;color:#1E1A4A;">{_e(label)}</p>
                  <p style="margin:0;font-family:\\'DM Sans\\',Arial,sans-serif;font-size:12px;color:#555;line-height:1.6;">This section was skipped.</p>
                </td>
                <td width="52" valign="top" align="right" style="padding-left:12px;">
                  <span style="display:inline-block;background:#EEEDFE;color:#534AB7;font-family:\\'DM Sans\\',Arial,sans-serif;font-size:12px;font-weight:600;padding:4px 8px;border-radius:6px;white-space:nowrap;">NA</span>
                </td>
              </tr>
            </table>
          </td>
        </tr>
      </table>
    </td></tr>
""")
            continue

        fill_w = int((score / 20.0) * 100)
        empty_w = 100 - fill_w
        if fill_w >= 100:
            bar_tds = '<td width="100%" height="4" style="background:#7F77DD;border-radius:3px;font-size:0;">&nbsp;</td>'
        elif fill_w <= 0:
            bar_tds = '<td width="100%" height="4" style="background:#E0DDD8;border-radius:3px;font-size:0;">&nbsp;</td>'
        else:
            bar_tds = (f'<td width="{fill_w}%" height="4" style="background:#7F77DD;border-radius:3px 0 0 3px;font-size:0;">&nbsp;</td>'
                       f'<td width="{empty_w}%" height="4" style="background:#E0DDD8;border-radius:0 3px 3px 0;font-size:0;">&nbsp;</td>')

        if is_low_visibility:
            badge_color = "#E0E0E0"
            badge_text = "#555555"
            badge_label = "Low Visibility"
            commentary = "Responses in some areas indicate limited visibility into practices, which may suggest the need for greater communication or cross-functional awareness."
        else:
            if score <= 6:
                badge_color = "#FFF0F0"
                badge_text = "#C0392B"
                badge_label = "Foundational"
                commentary = DIMENSION_COMMENTARY.get(key, {}).get("low", "")
            elif score <= 14:
                badge_color = "#FFF8DC"
                badge_text = "#8B6914"
                badge_label = "Early Progress"
                commentary = DIMENSION_COMMENTARY.get(key, {}).get("med", "")
            else:
                badge_color = "#EDFFD4"
                badge_text = "#3A7A00"
                badge_label = "Developing"
                commentary = DIMENSION_COMMENTARY.get(key, {}).get("high", "")

        display_score = f"{score:g}" if isinstance(score, float) and score.is_integer() else f"{score:.1f}" if isinstance(score, float) else score

        segment_cards.append(f"""
    <!-- SEGMENT: {label} -->
    <tr><td style="background:#FFFFFF;padding:0 40px 12px;">
      <table width="100%" cellpadding="0" cellspacing="0" role="presentation" style="background:#F9F8FF;border-radius:10px;overflow:hidden;border:1px solid #E2DDD4;">
        <tr>
          <td style="padding:14px 16px;">
            <table width="100%" cellpadding="0" cellspacing="0" role="presentation">
              <tr>
                <td>
                  <span style="display:inline-block;background:{badge_color};color:{badge_text};font-family:\\'DM Sans\\',Arial,sans-serif;font-size:10px;font-weight:700;padding:2px 6px;border-radius:4px;text-transform:uppercase;margin-bottom:6px;">{badge_label}</span>
                  <p style="margin:0 0 2px;font-family:\\'DM Sans\\',Arial,sans-serif;font-size:13px;font-weight:600;color:#1E1A4A;">{_e(label)}</p>
                  <!-- bar -->
                  <table width="100%" cellpadding="0" cellspacing="0" role="presentation" style="margin:6px 0 8px;"><tr>
                    {bar_tds}
                  </tr></table>
                  <p style="margin:0;font-family:\\'DM Sans\\',Arial,sans-serif;font-size:12px;color:#555;line-height:1.6;">{_e(commentary)}</p>
                </td>
                <td width="52" valign="top" align="right" style="padding-left:12px;">
                  <span style="display:inline-block;background:#EEEDFE;color:#534AB7;font-family:\\'DM Sans\\',Arial,sans-serif;font-size:12px;font-weight:600;padding:4px 8px;border-radius:6px;white-space:nowrap;">{display_score} / 20</span>
                </td>
              </tr>
            </table>
          </td>
        </tr>
      </table>
    </td></tr>
""")

    scale_levels = [
        {"num": 1, "name": "Foundational", "color": "#D3D1C7", "text_color": "#888", "weight": "normal", "label": "Level 1<br>Foundational"},
        {"num": 2, "name": "Early Progress", "color": "#D3D1C7", "text_color": "#888", "weight": "normal", "label": "Level 2<br>Early Progress"},
        {"num": 3, "name": "Developing", "color": "#D3D1C7", "text_color": "#888", "weight": "normal", "label": "Level 3<br>Developing"},
    ]
    for lvl in scale_levels:
        if lvl["num"] == active_level:
            lvl["color"] = "#7F77DD"
            lvl["text_color"] = "#534AB7"
            lvl["weight"] = "600"
            lvl["label"] = f'Level {lvl["num"]} ← You<br>{lvl["name"]}'

    scale_html = []
    for lvl in scale_levels:
        scale_html.append(f"""
          <td width="33%" align="center" style="padding:0 3px;">
            <table width="100%" cellpadding="0" cellspacing="0" role="presentation">
              <tr><td height="6" style="background:{lvl["color"]};border-radius:3px;font-size:0;">&nbsp;</td></tr>
              <tr><td style="padding-top:5px;font-family:'DM Sans',Arial,sans-serif;font-size:10px;color:{lvl["text_color"]};font-weight:{lvl["weight"]};text-align:center;">{lvl["label"]}</td></tr>
            </table>
          </td>
        """)
    scale_row_html = "\n".join(scale_html)

    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>NeuroMark Audit — {_e(company_name)}</title>
<!--[if mso]>
<noscript>
<xml><o:OfficeDocumentSettings><o:PixelsPerInch>96</o:PixelsPerInch></o:OfficeDocumentSettings></xml>
</noscript>
<![endif]-->
<style>
  @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600&family=DM+Serif+Display&display=swap');
  body {{ margin: 0; padding: 0; background-color: #F4F2F0; font-family: 'DM Sans', Arial, sans-serif; -webkit-text-size-adjust: 100%; -ms-text-size-adjust: 100%; }}
  table {{ border-collapse: collapse; mso-table-lspace: 0pt; mso-table-rspace: 0pt; }}
  img {{ border: 0; outline: none; text-decoration: none; -ms-interpolation-mode: bicubic; display: block; }}
  a {{ color: #534AB7; text-decoration: none; }}
  .radar-label {{ font-family: 'DM Sans', Arial, sans-serif; font-size: 10px; fill: #888; }}
  .radar-axis {{ stroke: #E0DDD8; stroke-width: 1; }}
  .radar-ring {{ fill: none; stroke: #E0DDD8; stroke-width: 0.8; }}
  .radar-area {{ fill: rgba(127,119,221,0.15); stroke: #7F77DD; stroke-width: 2; }}
  .radar-dot {{ fill: #7F77DD; stroke: #fff; stroke-width: 2; }}
  .bar-bg {{ fill: #EAE8E3; }}
  .bar-fill {{ fill: #7F77DD; }}
  @media only screen and (max-width: 620px) {{
    .email-wrapper {{ width: 100% !important; }}
    .metric-cell {{ display: block !important; width: 100% !important; margin-bottom: 10px; }}
    .metric-table {{ width: 100% !important; }}
    .seg-icon-cell {{ display: none; }}
  }}
</style>
</head>
<body style="margin:0;padding:0;background-color:#FFFFFF;">
<div style="display:none;max-height:0;overflow:hidden;mso-hide:all;">Your NeuroMark Audit results for {_e(company_name)} — {_e(overall_level)} ({overall_avg_display}/20) &nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;</div>
<table width="100%" cellpadding="0" cellspacing="0" role="presentation" style="background-color:#FFFFFF;">
<tr><td align="center" style="padding: 24px 0 48px;">
  <table class="email-wrapper" width="600" cellpadding="0" cellspacing="0" role="presentation" style="max-width:600px;width:100%;">
    <tr><td style="background:#1E1A4A;border-radius:16px 16px 0 0;padding:36px 40px 32px;">
      <table width="100%" cellpadding="0" cellspacing="0" role="presentation">
        <tr>
          <td>
            <p style="margin:0 0 20px;font-family:'DM Sans',Arial,sans-serif;font-size:13px;font-weight:600;letter-spacing:2px;color:#AFA9EC;text-transform:uppercase;">Orchvate</p>
            <h1 style="margin:0 0 6px;font-family:'DM Serif Display',Georgia,serif;font-size:28px;font-weight:400;color:#FFFFFF;line-height:1.2;">Neurodiversity<br>NeuroMark Audit</h1>
            <p style="margin:0;font-family:'DM Sans',Arial,sans-serif;font-size:14px;color:#AFA9EC;">{_e(name)} {(' (' + _e(designation) + ')') if designation else ''} &nbsp;·&nbsp; {_e(company_name)} {(' · ' + _e(contact_number)) if contact_number else ''} &nbsp;·&nbsp; {month_year}</p>
          </td>
          <td width="100" align="right" valign="top">
            <svg width="84" height="84" viewBox="0 0 84 84" xmlns="http://www.w3.org/2000/svg" aria-label="Score {overall_avg_display} out of 20">
              <circle cx="42" cy="42" r="36" fill="none" stroke="rgba(255,255,255,0.1)" stroke-width="6"/>
              <circle cx="42" cy="42" r="36" fill="none" stroke="#7F77DD" stroke-width="6" stroke-dasharray="{dash} 226.2" stroke-dashoffset="0" stroke-linecap="round" transform="rotate(-90 42 42)"/>
              <text x="42" y="38" text-anchor="middle" font-family="'DM Sans',Arial,sans-serif" font-size="18" font-weight="600" fill="#FFFFFF">{overall_avg_display}</text>
              <text x="42" y="52" text-anchor="middle" font-family="'DM Sans',Arial,sans-serif" font-size="10" fill="#AFA9EC">of 20</text>
            </svg>
          </td>
        </tr>
      </table>
    </td></tr>
    <tr><td style="background:#FFFFFF;padding:28px 40px 0;">
      <p style="margin:0;font-family:'DM Sans',Arial,sans-serif;font-size:15px;color:#444;line-height:1.6;">Dear <strong style="color:#1E1A4A;">{_e(name)}</strong>{(' (' + _e(designation) + ')') if designation else ''},<br>Thank you for completing the NeuroMark Audit. Here is a summary of your results.</p>
    </td></tr>
    <tr><td style="background:#FFFFFF;padding:20px 40px 24px;">
      <table width="100%" cellpadding="0" cellspacing="0" role="presentation">
        <tr>
          <td class="metric-cell" width="33%" valign="top" style="padding-right:8px;">
            <table class="metric-table" width="100%" cellpadding="0" cellspacing="0" role="presentation">
              <tr><td style="background:#F4F2F0;border-radius:10px;padding:14px 16px;">
                <p style="margin:0 0 4px;font-family:'DM Sans',Arial,sans-serif;font-size:11px;color:#888;letter-spacing:0.5px;text-transform:uppercase;">Overall score</p>
                <p style="margin:0 0 8px;font-family:'DM Serif Display',Georgia,serif;font-size:24px;color:#1E1A4A;">{overall_avg_display} / 20</p>
                <table width="100%" cellpadding="0" cellspacing="0" role="presentation"><tr>{overall_progress_tds}</tr></table>
              </td></tr>
            </table>
          </td>
          <td class="metric-cell" width="33%" valign="top" style="padding:0 4px;">
            <table class="metric-table" width="100%" cellpadding="0" cellspacing="0" role="presentation">
              <tr><td style="background:#F4F2F0;border-radius:10px;padding:14px 16px;">
                <p style="margin:0 0 4px;font-family:'DM Sans',Arial,sans-serif;font-size:11px;color:#888;letter-spacing:0.5px;text-transform:uppercase;">Maturity level</p>
                <p style="margin:0 0 4px;font-family:'DM Serif Display',Georgia,serif;font-size:22px;color:#1E1A4A;">Level {active_level}</p>
                <p style="margin:0;font-family:'DM Sans',Arial,sans-serif;font-size:12px;color:#7F77DD;font-weight:600;">{_e(level_desc_str)}</p>
              </td></tr>
            </table>
          </td>
          <td class="metric-cell" width="33%" valign="top" style="padding-left:8px;">
            <table class="metric-table" width="100%" cellpadding="0" cellspacing="0" role="presentation">
              <tr><td style="background:#F4F2F0;border-radius:10px;padding:14px 16px;">
                <p style="margin:0 0 4px;font-family:'DM Sans',Arial,sans-serif;font-size:11px;color:#888;letter-spacing:0.5px;text-transform:uppercase;">Segments assessed</p>
                <p style="margin:0 0 4px;font-family:'DM Serif Display',Georgia,serif;font-size:24px;color:#1E1A4A;">{len(valid_sections)}</p>
                <p style="margin:0;font-family:'DM Sans',Arial,sans-serif;font-size:12px;color:#888;">{domains_subtitle}</p>
              </td></tr>
            </table>
          </td>
        </tr>
      </table>
    </td></tr>
    <tr><td style="background:#FFFFFF;padding:0 40px 28px;">
      <table width="100%" cellpadding="0" cellspacing="0" role="presentation">
        <tr>
          <td width="4" style="background:#7F77DD;border-radius:4px;">&nbsp;</td>
          <td style="padding:14px 16px;background:#F7F6FF;border-radius:0 10px 10px 0;">
            <p style="margin:0 0 4px;font-family:'DM Sans',Arial,sans-serif;font-size:11px;font-weight:600;color:#7F77DD;letter-spacing:0.5px;text-transform:uppercase;">Inclusion Progress Summary</p>
            <p style="margin:0;font-family:'DM Sans',Arial,sans-serif;font-size:14px;color:#444;line-height:1.7;">{_e(synopsis)}</p>
          </td>
        </tr>
      </table>
    </td></tr>
    <tr><td style="background:#FFFFFF;padding:0 40px 32px;">
      <p style="margin:0 0 16px;font-family:'DM Sans',Arial,sans-serif;font-size:14px;font-weight:600;color:#1E1A4A;letter-spacing:0.2px;">Scores by segment</p>
      <table width="100%" cellpadding="0" cellspacing="0" role="presentation">
        <tr><td align="center">
          <img src="{quickchart_url}" width="500" height="340" style="max-width:100%;height:auto;display:block;margin:0 auto;" alt="Radar chart showing segment scores">
        </td></tr>
      </table>
    </td></tr>
    <tr><td style="background:#FFFFFF;padding:0 40px 16px;">
      <p style="margin:0;font-family:'DM Sans',Arial,sans-serif;font-size:14px;font-weight:600;color:#1E1A4A;letter-spacing:0.2px;">Segment breakdown</p>
    </td></tr>
    {"".join(segment_cards)}
    <tr><td style="background:#FFFFFF;padding:0 40px 32px;">
      <p style="margin:0 0 12px;font-family:'DM Sans',Arial,sans-serif;font-size:14px;font-weight:600;color:#1E1A4A;">Maturity scale</p>
      <table width="100%" cellpadding="0" cellspacing="0" role="presentation">
        <tr>{scale_row_html}</tr>
      </table>
    </td></tr>
    <tr><td style="background:#FFFFFF;padding:0 40px 0;">
      <table width="100%" cellpadding="0" cellspacing="0" role="presentation" style="background:#F4F2F0;border-radius:12px;">
        <tr><td style="padding:24px 24px;">
          <p style="margin:0 0 8px;font-family:'DM Sans',Arial,sans-serif;font-size:14px;font-weight:600;color:#1E1A4A;">Explore your next steps</p>
          <p style="margin:0 0 16px;font-family:'DM Sans',Arial,sans-serif;font-size:13px;color:#555;line-height:1.6;">We would be happy to offer a complimentary conversation to walk through these results in more detail, reflect on what they mean for your organisation, and explore what a possible next phase of your neuro-inclusion journey could look like.</p>
          <a href="{booking_url}" style="display:inline-block;background:#1E1A4A;color:#FFFFFF;font-family:'DM Sans',Arial,sans-serif;font-size:13px;font-weight:600;padding:12px 24px;border-radius:8px;text-decoration:none;">Book a complimentary call →</a>
        </td></tr>
      </table>
    </td></tr>
    <tr><td style="background:#FFFFFF;border-radius:0 0 16px 16px;padding:28px 40px 32px;">
      <table width="100%" cellpadding="0" cellspacing="0" role="presentation">
        <tr>
          <td>
            <p style="margin:0 0 2px;font-family:'DM Sans',Arial,sans-serif;font-size:13px;color:#888;">Best regards,</p>
            <p style="margin:0;font-family:'DM Sans',Arial,sans-serif;font-size:13px;font-weight:600;color:#1E1A4A;">The Orchvate Team</p>
          </td>
          <td align="right" valign="bottom">
            <p style="margin:0;font-family:'DM Sans',Arial,sans-serif;font-size:11px;color:#bbb;">orchvate.com</p>
          </td>
        </tr>
      </table>
    </td></tr>
    <tr><td height="8" style="background:#FFFFFF;">&nbsp;</td></tr>
  </table>
</td></tr>
</table>
</body>
</html>"""
    return html_content
