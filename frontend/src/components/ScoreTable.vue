<template>
  <div class="score-breakdown-wrapper">
    <!-- Optional Respondent Meta Header -->
    <div v-if="data?.name || data?.email || data?.designation" class="respondent-meta-header">
      <div class="rmh-left">
        <div class="rmh-avatar">{{ getInitials(data.name || data.email) }}</div>
        <div>
          <div class="rmh-name-row">
            <span class="rmh-name">{{ data.name || 'Anonymous Respondent' }}</span>
            <span v-if="data.submission_source" class="rmh-method-tag" :class="data.submission_source.toLowerCase()">
              {{ data.submission_source === 'INVITATION' ? '🔗 Invitation Link' : '🌐 Direct Website' }}
            </span>
            <span v-if="data.weight != null" class="rmh-weight-tag">
              Weight: {{ data.weight }}×
            </span>
          </div>
          <div class="rmh-details">
            <span v-if="data.designation" class="rmh-detail-item"><strong>Role:</strong> {{ data.designation }}</span>
            <span v-if="data.function || data.answers?.function" class="rmh-detail-item"><strong>Function:</strong> {{ data.function || data.answers?.function }}</span>
            <span v-if="data.email" class="rmh-detail-item"><strong>Email:</strong> {{ data.email }}</span>
          </div>
        </div>
      </div>
      <div class="rmh-right">
        <div class="rmh-score-box">
          <span class="rmh-score-num">{{ data.overall_avg != null ? data.overall_avg : '—' }}</span>
          <span class="rmh-score-denom">/ 20</span>
        </div>
        <span class="maturity-badge" :class="getMaturityClass(data.overall_avg)">
          {{ data.overall_level || 'Pending' }}
        </span>
      </div>
    </div>

    <!-- Explanatory Header -->
    <div class="scoring-explanation-note">
      <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2">
        <circle cx="12" cy="12" r="10"></circle>
        <line x1="12" y1="16" x2="12" y2="12"></line>
        <line x1="12" y1="8" x2="12.01" y2="8"></line>
      </svg>
      <span>
        <strong>Transparent Score Breakdown:</strong> Each pillar consists of 5 questions.
        Response marks: <strong>Yes = 4 marks</strong>, <strong>Partially = 2 marks</strong>, <strong>No / Not Sure = 0 marks</strong> (max 20 per pillar).
        The overall index is the average across all 8 core pillars.
      </span>
    </div>

    <table class="scores-table">
      <thead>
        <tr>
          <th style="width: 32%">Pillar &amp; Dimension</th>
          <th style="width: 33%">Score &amp; Progress</th>
          <th style="width: 25%">Maturity Level</th>
          <th style="width: 10%; text-align: center">Breakdown</th>
        </tr>
      </thead>
      <template v-for="s in sections" :key="s.key">
        <tbody>
          <tr
            class="section-row"
            :class="{ 'is-expanded': expandedSection === s.key }"
            @click="toggleSection(s.key)"
          >
            <td class="section-name">
              <span class="bullet-dot"></span>
              <div>
                <strong class="sec-title">{{ s.label }}</strong>
                <span class="sec-dim-code">Dimension {{ s.key.toUpperCase() }}</span>
              </div>
            </td>
            <td>
              <div class="score-progress-wrap">
                <span class="score-num">
                  {{ data[`${s.key}_score`] != null ? data[`${s.key}_score`] : 0 }} / 20
                </span>
                <div class="progress-bar-bg">
                  <div
                    class="progress-bar-fill"
                    :style="{ width: `${Math.min(100, ((data[`${s.key}_score`] || 0) / 20) * 100)}%` }"
                  ></div>
                </div>
              </div>
            </td>
            <td>
              <span class="maturity-badge" :class="getMaturityClass(data[`${s.key}_score`])">
                {{ data[`${s.key}_level`] || getCalculatedLevel(data[`${s.key}_score`]) }}
              </span>
            </td>
            <td class="chevron-cell">
              <span class="inspect-text">{{ expandedSection === s.key ? 'Hide ▲' : 'Inspect ▼' }}</span>
            </td>
          </tr>
          
          <!-- Expanded Transparent Q&A Row -->
          <tr v-if="expandedSection === s.key" class="details-row">
            <td colspan="4">
              <div class="qa-details-container">
                <!-- Section Calculation Summary Banner -->
                <div class="section-calc-summary">
                  <span class="scs-title">Calculation for {{ s.label }}:</span>
                  <span class="scs-formula">
                    {{ getSectionCalcFormula(s) }}
                  </span>
                </div>

                <!-- Questions List -->
                <div v-for="(q, qi) in s.questions" :key="q.field" class="qa-item">
                  <div class="qa-top-row">
                    <div class="qa-q-text">
                      <span class="qa-index">{{ q.field.toUpperCase() }}</span>
                      {{ q.text }}
                    </div>
                  </div>

                  <div class="qa-scoring-breakdown">
                    <div class="qa-response-group">
                      <span class="qa-label">Response:</span>
                      <span class="badge" :class="getAnswerBadgeClass(getAnswerValue(q.field))">
                        {{ getAnswerValue(q.field) || 'Not answered' }}
                      </span>
                    </div>

                    <div class="qa-marks-group">
                      <span class="qa-label">Marks Awarded:</span>
                      <span v-if="isNA(getAnswerValue(q.field))" class="marks-pill marks-zero">
                        <strong>Excluded</strong> (N/A)
                      </span>
                      <template v-else>
                        <span class="marks-pill" :class="getMarksPillClass(getAnswerValue(q.field))">
                          <strong>{{ getMarksAwarded(getAnswerValue(q.field)) }}</strong> / 4 max marks
                        </span>
                        <span class="qa-marks-calc">
                          ({{ getAnswerValue(q.field) || 'None' }} = {{ getMarksAwarded(getAnswerValue(q.field)) }} pts · weight 1.0)
                        </span>
                      </template>
                    </div>
                  </div>
                </div>
              </div>
            </td>
          </tr>
        </tbody>
      </template>
      
      <!-- Overall Average Reconciliation Row -->
      <tbody>
        <tr class="overall-row">
          <td>
            <div class="overall-title-wrap">
              <strong>Overall Weighted NIWI Index</strong>
              <span class="overall-subtitle">Reconciled average of 8 pillars</span>
            </div>
          </td>
          <td>
            <div class="score-progress-wrap">
              <span class="score-num">
                <strong>{{ data.overall_avg != null ? data.overall_avg : 0 }}</strong>
                <span class="score-denom"> / 20</span>
                <span class="score-avg">({{ Math.round(((data.overall_avg || 0) / 20) * 100) }}%)</span>
              </span>
              <div class="progress-bar-bg">
                <div
                  class="progress-bar-fill overall-fill"
                  :style="{ width: `${Math.min(100, ((data.overall_avg || 0) / 20) * 100)}%` }"
                ></div>
              </div>
            </div>
          </td>
          <td>
            <span class="maturity-badge overall-badge" :class="getMaturityClass(data.overall_avg)">
              {{ data.overall_level || getCalculatedLevel(data.overall_avg) }}
            </span>
          </td>
          <td></td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<script setup>
import { ref, computed } from "vue";

const props = defineProps({
  data: {
    type: Object,
    required: true,
  },
  dbSections: {
    type: Array,
    default: null,
  },
});

const expandedSection = ref(null);

function toggleSection(key) {
  expandedSection.value = expandedSection.value === key ? null : key;
}

function getInitials(name) {
  if (!name) return 'EMP';
  const clean = name.replace(/[^a-zA-Z0-9\s]/g, '').trim();
  const words = clean.split(/\s+/);
  if (words.length >= 2) {
    return (words[0][0] + words[1][0]).toUpperCase();
  }
  return clean.slice(0, 2).toUpperCase() || 'EMP';
}

function getAnswerBadgeClass(val) {
  if (!val) return 'badge-notsure';
  const v = String(val).toLowerCase().trim();
  if (v === 'yes') return 'badge-yes';
  if (v === 'partially') return 'badge-partially';
  if (v === 'no') return 'badge-no';
  return 'badge-notsure';
}

function getMaturityClass(score) {
  if (score === undefined || score === null || score === 'NA') return 'badge-notsure';
  const s = parseFloat(score);
  if (s <= 6) return 'badge-no';
  if (s <= 14) return 'badge-partially';
  return 'badge-yes';
}

function getCalculatedLevel(score) {
  if (score === undefined || score === null || score === 'NA') return 'Not applicable';
  const s = parseFloat(score);
  if (s <= 6) return 'Level 1 — Foundational';
  if (s <= 14) return 'Level 2 — Early Progress';
  return 'Level 3 — Developing';
}

function getMarksAwarded(val) {
  if (!val) return 0;
  const v = String(val).toLowerCase().trim();
  if (v === 'yes') return 4;
  if (v === 'partially') return 2;
  return 0; // No, Not Sure, NA
}

function getMarksPillClass(val) {
  const marks = getMarksAwarded(val);
  if (marks === 4) return 'marks-full';
  if (marks === 2) return 'marks-partial';
  return 'marks-zero';
}

function getAnswerValue(field) {
  if (!props.data) return null;
  if (props.data[field] != null && props.data[field] !== '') return props.data[field];
  if (props.data.answers && typeof props.data.answers === 'object' && props.data.answers[field] != null) {
    return props.data.answers[field];
  }
  return null;
}

function isNA(val) {
  if (!val) return false;
  const v = String(val).toUpperCase().trim();
  return v === 'NA' || v === 'N/A';
}

function getSectionCalcFormula(sec) {
  const secScore = props.data?.[`${sec.key}_score`];
  if (secScore === 'NA' || secScore === null) {
    return 'Section marked Not Applicable (Excluded from overall index)';
  }
  let total = 0;
  let maxApplicable = 0;
  const items = sec.questions.map(q => {
    const ans = getAnswerValue(q.field);
    if (isNA(ans)) {
      return `${q.field.toUpperCase()}: N/A (Excluded)`;
    }
    const marks = getMarksAwarded(ans);
    total += marks;
    maxApplicable += 4;
    return `${q.field.toUpperCase()}: ${marks}pts (${ans || 'Unanswered'})`;
  });
  if (maxApplicable === 0) {
    return 'Not applicable (0 applicable questions)';
  }
  const maxTotal = sec.questions.length * 4;
  const pct = Math.round((total / maxApplicable) * 100);
  if (maxApplicable === maxTotal) {
    return `${items.join(' + ')} = ${total} / ${maxTotal} marks earned (${pct}%)`;
  }
  const rescaled = Number(((total / maxApplicable) * maxTotal).toFixed(2));
  return `${items.join(' + ')} = ${total} / ${maxApplicable} applicable marks → rescaled to ${rescaled} / ${maxTotal} (${pct}%)`;
}

// ─── Canonical NIWI Standard Sections (Q5–Q44) ─────────
const FALLBACK_SECTIONS = [
  {
    key: "lc",
    label: "Leadership & Culture",
    questions: [
      { field: "q5",  text: "Does your organisation have a clearly defined neurodiversity inclusion strategy with specific, time-bound objectives?" },
      { field: "q6",  text: "Is a senior leader (C-suite or equivalent) explicitly accountable for neurodiversity inclusion?" },
      { field: "q7",  text: "Do senior leaders receive training on neuro-inclusion and actively model inclusive behaviors?" },
      { field: "q8",  text: "Do you have an active neurodiversity-focused employee resource group (ERG) or network that is supported and heard?" },
      { field: "q9",  text: "Does your organisation publicly communicate its commitment to neuro-inclusion through actions and reporting?" }
    ]
  },
  {
    key: "ro",
    label: "Recruitment & Onboarding",
    questions: [
      { field: "q10", text: "Are job descriptions clear, concise, and aligned with the actual role, minimising jargon?" },
      { field: "q11", text: "Is the application process transparent and supportive, with multiple contact options to reduce anxiety?" },
      { field: "q12", text: "Do selection processes include practical or skills-based assessments rather than relying solely on interviews?" },
      { field: "q13", text: "Are interviews flexible and inclusive, with options like sharing questions in advance or alternative formats?" },
      { field: "q14", text: "Are new hires supported before starting with structured communication and early adjustment conversations?" }
    ]
  },
  {
    key: "we",
    label: "Work Environment & Adjustments",
    questions: [
      { field: "q15", text: "Workplace adjustments are available and accessible at all stages of the employee lifecycle (e.g., recruitment, onboarding, day-to-day work, progression, and transitions)." },
      { field: "q16", text: "There are clear, well-communicated pathways for employees to request adjustments or access support, and this information is easy to find and understand across the organisation." },
      { field: "q17", text: "Managers, HR, and people teams are equipped to explore, discuss, and implement workplace adjustments tailored to individual needs." },
      { field: "q18", text: "Where possible, inclusive practices are built into standard ways of working (e.g., flexible communication, clear documentation, meeting norms), reducing the need for individuals to request adjustments." },
      { field: "q19", text: "Adjustment policies and processes are regularly reviewed, using employee and manager feedback as well as data (where available) to assess effectiveness and improve over time." }
    ]
  },
  {
    key: "be",
    label: "Built Environment & Sensory",
    questions: [
      { field: "q20", text: "Workplace environments are designed or adapted using inclusive (universal design) principles to reduce sensory and accessibility barriers." },
      { field: "q21", text: "We consider sensory impact in environmental decisions (e.g., lighting, noise, colours, materials, odours) and take steps to minimise common stressors." },
      { field: "q22", text: "The physical workspace offers flexibility and choice in how and where employees work, including different workspace, seating and workstation options." },
      { field: "q23", text: "There are designated quiet or low-stimulation spaces available for employees to focus, take breaks, or regulate when needed." },
      { field: "q24", text: "Physical workplace barriers are addressed while hybrid/remote work remains available where it meets role requirements and individual needs." }
    ]
  },
  {
    key: "tm",
    label: "Talent Management & Development",
    questions: [
      { field: "q25", text: "Managers and team leads are trained on inclusive leadership practices and apply them in their day-to-day management." },
      { field: "q26", text: "Managers provide regular, structured and balanced feedback, considering workplace barriers or unmet adjustment needs that may affect performance." },
      { field: "q27", text: "Employees have access to support suited to their individual needs (e.g., coaching, wellbeing resources, or specialist support where needed) to help them work effectively and build on their strengths." },
      { field: "q28", text: "Learning and development opportunities are designed to be accessible and inclusive by default (e.g., clear content, flexible formats, self-paced options, inclusive assessments)." },
      { field: "q29", text: "Regular career and development conversations take place, using a strengths-based approach, with clear development plans and appropriate support to help employees progress." }
    ]
  },
  {
    key: "ca",
    label: "Communication & Accessibility",
    questions: [
      { field: "q30", text: "Employees are trained to communicate in neuro-inclusive ways, including understanding different communication styles and how to adapt for internal and external audiences." },
      { field: "q31", text: "Instructions, expectations, feedback and deadlines are communicated clearly, consistently and in a structured way to reduce ambiguity and support different information-processing needs." },
      { field: "q32", text: "Information is available in usable and accessible formats where needed (e.g., transcripts, captions, recordings), and accessibility features (e.g., screen reader compatibility, alt text, colour contrast) are actively supported and encouraged." },
      { field: "q33", text: "We use inclusive, respectful and non-stigmatising language when communicating about neurodiversity, recognising both individual strengths and the barriers or support needs people may experience." },
      { field: "q34", text: "Our organisation has structured mechanisms to collect, review and act on feedback from employees and external stakeholders on communication and accessibility, with clear ownership and follow-through." }
    ]
  },
  {
    key: "pc",
    label: "Products & Customer Experience",
    questions: [
      { field: "q35", text: "The organisation applies clear, structured and neuro-inclusive design principles across all its products, services and customer communication channels, including websites, digital platforms, social media and physical materials." },
      { field: "q36", text: "Customers are able to engage through a range of contact methods (e.g., email, phone, webchat, written communication), allowing them to choose what works best for them." },
      { field: "q37", text: "Physical customer environments are designed or adapted to reduce sensory overload where possible (e.g., managing noise, lighting, crowding, and visual stimuli)." },
      { field: "q38", text: "Employees involved in product design and customer service are trained in neurodiversity awareness and inclusive practices." },
      { field: "q39", text: "We regularly assess the neuro-inclusivity of products and customer interactions with input from neurodivergent users (e.g., through feedback, audits or user testing) and make improvements based on what we learn." }
    ]
  },
  {
    key: "sp",
    label: "Suppliers & Procurement",
    questions: [
      { field: "q40", text: "Documents and communications with suppliers are clear, structured, and presented in neuro-inclusive formats across both digital and physical channels." },
      { field: "q41", text: "When selecting new suppliers and reviewing existing suppliers, we consider their commitment to inclusive practices, including neurodiversity where possible." },
      { field: "q42", text: "Employees involved in procurement and supply chain management are trained in neurodiversity awareness and inclusive practices." },
      { field: "q43", text: "Suppliers and vendors are able to engage through a range of contact methods (e.g., email, phone, written communication), supporting different communication preferences." },
      { field: "q44", text: "There are clear opportunities for suppliers and partners to provide feedback on our processes, and this feedback is used to improve inclusivity over time." }
    ]
  }
];

const sections = computed(() =>
  props.dbSections && props.dbSections.length > 0 ? props.dbSections : FALLBACK_SECTIONS
);
</script>

<style scoped>
.score-breakdown-wrapper {
  display: flex;
  flex-direction: column;
  gap: 14px;
}

/* Respondent Meta Header */
.respondent-meta-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  background: #F8FAFC;
  border: 1.5px solid #E2E8F0;
  border-radius: 12px;
  padding: 12px 16px;
  flex-wrap: wrap;
  gap: 12px;
}

.rmh-left {
  display: flex;
  align-items: center;
  gap: 12px;
}

.rmh-avatar {
  width: 42px;
  height: 42px;
  border-radius: 8px;
  background: var(--primary, #161057);
  color: #FFFFFF;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 700;
  font-size: 0.95rem;
  letter-spacing: 0.05em;
  flex-shrink: 0;
}

.rmh-name-row {
  display: flex;
  align-items: center;
  gap: 8px;
  flex-wrap: wrap;
}

.rmh-name {
  font-family: var(--font-heading, 'Fraunces', serif);
  font-size: 1.05rem;
  font-weight: 700;
  color: var(--primary, #161057);
}

.rmh-method-tag {
  font-size: 0.72rem;
  font-weight: 600;
  padding: 2px 8px;
  border-radius: 99px;
}
.rmh-method-tag.direct { background: #eff6ff; color: #1d4ed8; border: 1px solid #bfdbfe; }
.rmh-method-tag.invitation { background: #fdf4ff; color: #9333ea; border: 1px solid #f0abfc; }

.rmh-weight-tag {
  font-size: 0.72rem;
  font-weight: 600;
  color: #475569;
  background: #E2E8F0;
  padding: 2px 8px;
  border-radius: 99px;
}

.rmh-details {
  display: flex;
  align-items: center;
  gap: 12px;
  font-size: 0.8rem;
  color: #64748B;
  margin-top: 3px;
  flex-wrap: wrap;
}

.rmh-right {
  display: flex;
  align-items: center;
  gap: 12px;
}

.rmh-score-box {
  display: flex;
  align-items: baseline;
  gap: 2px;
}
.rmh-score-num {
  font-size: 1.5rem;
  font-weight: 800;
  color: var(--primary, #161057);
  font-family: var(--font-heading, 'Fraunces', serif);
}
.rmh-score-denom {
  font-size: 0.85rem;
  color: #64748B;
  font-weight: 600;
}

/* Scoring Note */
.scoring-explanation-note {
  display: flex;
  align-items: flex-start;
  gap: 8px;
  background: #F0FDF4;
  border: 1px solid #BBF7D0;
  border-radius: 8px;
  padding: 10px 14px;
  font-size: 0.82rem;
  color: #166534;
  line-height: 1.45;
}
.scoring-explanation-note svg {
  flex-shrink: 0;
  margin-top: 2px;
  color: #04907C;
}

/* Table */
.scores-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 0.875rem;
  background: #FFFFFF;
  border: 1.5px solid rgba(22, 16, 87, 0.12);
  border-radius: 10px;
  overflow: hidden;
}

.scores-table th {
  padding: 10px 14px;
  text-align: left;
  font-size: 0.72rem;
  font-weight: 700;
  text-transform: uppercase;
  color: var(--primary, #161057);
  background: #F8FAFC;
  border-bottom: 2px solid var(--primary, #161057);
  letter-spacing: 0.04em;
}

.section-row {
  cursor: pointer;
  border-bottom: 1px solid #E2E8F0;
  transition: background 0.15s ease;
}
.section-row:hover { background: #F8FAFC; }
.section-row.is-expanded { background: #F1F5F9; }

.section-row td {
  padding: 10px 14px;
  vertical-align: middle;
}

.section-name {
  display: flex;
  align-items: center;
  gap: 10px;
}

.sec-title {
  display: block;
  font-size: 0.88rem;
  color: var(--primary, #161057);
}

.sec-dim-code {
  display: block;
  font-size: 0.7rem;
  color: #64748B;
  text-transform: uppercase;
  font-weight: 600;
}

.bullet-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: var(--accent, #04907C);
  flex-shrink: 0;
}

/* Progress bar */
.score-progress-wrap {
  display: flex;
  align-items: center;
  gap: 10px;
}

.score-num {
  font-family: 'Geist', monospace;
  font-size: 0.85rem;
  font-weight: 700;
  min-width: 65px;
  color: var(--primary, #161057);
}

.progress-bar-bg {
  flex: 1;
  max-width: 120px;
  height: 8px;
  background: #E2E8F0;
  border-radius: 99px;
  overflow: hidden;
}

.progress-bar-fill {
  height: 100%;
  background: var(--accent, #04907C);
  border-radius: 99px;
  transition: width 0.3s ease;
}
.overall-fill {
  background: var(--primary, #161057);
}

/* Inspect button */
.chevron-cell {
  text-align: center;
}
.inspect-text {
  font-size: 0.75rem;
  font-weight: 700;
  color: var(--primary, #161057);
  background: #FFFFFF;
  border: 1px solid #CBD5E1;
  padding: 3px 8px;
  border-radius: 6px;
  transition: all 0.15s ease;
}
.section-row:hover .inspect-text {
  background: var(--primary, #161057);
  color: #FFFFFF;
  border-color: var(--primary, #161057);
}

/* Maturity badges */
.maturity-badge {
  display: inline-flex;
  align-items: center;
  padding: 3px 9px;
  border-radius: 99px;
  font-size: 0.72rem;
  font-weight: 700;
  border: 1px solid currentColor;
}
.badge-yes {
  background: #D1FAE5;
  color: #065F46;
  border-color: #A7F3D0;
}
.badge-partially {
  background: #FEF3C7;
  color: #92400E;
  border-color: #FDE68A;
}
.badge-no {
  background: #FEE2E2;
  color: #991B1B;
  border-color: #FECACA;
}
.badge-notsure {
  background: #F1F5F9;
  color: #475569;
  border-color: #CBD5E1;
}

/* Details Expansion */
.details-row td {
  padding: 0 !important;
  background: #FAFBFD;
  border-bottom: 2px solid #CBD5E1;
}

.qa-details-container {
  padding: 14px 18px;
  border-left: 4px solid var(--accent, #04907C);
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.section-calc-summary {
  background: #F0FDF4;
  border: 1px solid #BBF7D0;
  border-radius: 8px;
  padding: 8px 12px;
  font-size: 0.8rem;
  color: #166534;
  display: flex;
  flex-direction: column;
  gap: 2px;
}
.scs-title {
  font-weight: 700;
}
.scs-formula {
  font-family: 'Geist', monospace;
  font-size: 0.75rem;
  color: #047857;
}

.qa-item {
  display: flex;
  flex-direction: column;
  gap: 6px;
  padding-bottom: 10px;
  border-bottom: 1px dashed #E2E8F0;
}
.qa-item:last-child {
  border-bottom: none;
  padding-bottom: 0;
}

.qa-q-text {
  font-size: 0.85rem;
  font-weight: 600;
  color: var(--primary, #161057);
  line-height: 1.45;
}
.qa-index {
  font-family: 'Geist', monospace;
  font-weight: 800;
  color: #64748B;
  background: #E2E8F0;
  padding: 1px 5px;
  border-radius: 4px;
  font-size: 0.75rem;
  margin-right: 6px;
}

.qa-scoring-breakdown {
  display: flex;
  align-items: center;
  gap: 16px;
  flex-wrap: wrap;
  padding-left: 28px;
}

.qa-response-group, .qa-marks-group {
  display: flex;
  align-items: center;
  gap: 6px;
}

.qa-label {
  font-size: 0.72rem;
  font-weight: 700;
  color: #64748B;
  text-transform: uppercase;
  letter-spacing: 0.04em;
}

.marks-pill {
  font-size: 0.75rem;
  padding: 2px 8px;
  border-radius: 6px;
  border: 1px solid currentColor;
}
.marks-full {
  background: #ECFDF5;
  color: #047857;
  border-color: #A7F3D0;
}
.marks-partial {
  background: #FFFBEB;
  color: #B45309;
  border-color: #FDE68A;
}
.marks-zero {
  background: #FEE2E2;
  color: #991B1B;
  border-color: #FECACA;
}

.qa-marks-calc {
  font-size: 0.75rem;
  color: #64748B;
  font-family: 'Geist', monospace;
}

/* Overall Row */
.overall-row td {
  background: #F8FAFC;
  padding: 14px;
  border-top: 2px solid var(--primary, #161057);
}

.overall-title-wrap {
  display: flex;
  flex-direction: column;
}
.overall-title-wrap strong {
  font-size: 0.95rem;
  color: var(--primary, #161057);
}
.overall-subtitle {
  font-size: 0.72rem;
  color: #64748B;
}

.overall-badge {
  font-size: 0.75rem;
}
</style>
