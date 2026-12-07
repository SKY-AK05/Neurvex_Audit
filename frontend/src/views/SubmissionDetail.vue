<template>
  <div>
    <!-- Back -->
    <button class="back-btn" @click="$router.push('/admin/submissions')">
      ← Back to submissions
    </button>

    <p v-if="loading" class="loading">Loading…</p>
    <p v-else-if="error" class="alert alert-error">{{ error }}</p>

    <template v-else-if="sub">

      <!-- Respondent -->
      <div class="card">
        <div class="card-header-row">
          <h2>Respondent</h2>
          <div class="header-actions">
            <button 
              class="btn-secondary-small" 
              @click="openReassignModal"
              type="button"
              style="margin-right: 8px;"
            >
              🔄 Change Organisation
            </button>
            <button 
              v-if="hasChanges" 
              class="btn-save-inline" 
              @click="saveRespondent"
              :disabled="savingRespondent"
              type="button"
            >
              {{ savingRespondent ? 'Saving...' : '💾 Save Changes' }}
            </button>
            <span v-if="editMsg" :class="`inline-msg msg-${editMsgType}`">{{ editMsg }}</span>
          </div>
        </div>
        <div class="info-grid">
          <!-- Editable fields -->
          <div class="info-item editable">
            <label>Name</label>
            <input 
              v-model="editForm.name" 
              type="text" 
              class="inline-edit-input"
              placeholder="Enter name"
              @input="onFieldChange"
            />
          </div>
          <div class="info-item editable">
            <label>Organisation</label>
            <input 
              v-model="editForm.company_name" 
              type="text" 
              class="inline-edit-input"
              placeholder="Enter organisation"
              @input="onFieldChange"
            />
          </div>
          <div class="info-item editable">
            <label>Job Role / Designation</label>
            <input 
              v-model="editForm.designation" 
              type="text" 
              class="inline-edit-input"
              placeholder="Enter designation"
              @input="onFieldChange"
            />
          </div>
          <div class="info-item editable">
            <label>Email</label>
            <input 
              v-model="editForm.email" 
              type="email" 
              class="inline-edit-input"
              placeholder="Enter email"
              @input="onFieldChange"
            />
          </div>
          <div class="info-item editable">
            <label>Contact</label>
            <input 
              v-model="editForm.contact_number" 
              type="text" 
              class="inline-edit-input"
              placeholder="Enter contact number"
              @input="onFieldChange"
            />
          </div>
          
          <!-- Read-only fields -->
          <div class="info-item">
            <label>Submitted</label>
            <span>{{ fmtDate(sub.submitted_at) }}</span>
          </div>
          <div class="info-item">
            <label>Function / Department</label>
            <span>{{ sub.function || '—' }}{{ sub.function_other ? ` (${sub.function_other})` : '' }}</span>
          </div>
          <div class="info-item">
            <label>Country</label>
            <span>{{ sub.country || '—' }}</span>
          </div>
          <div class="info-item" v-if="sub.state_ut">
            <label>State / UT (India)</label>
            <span>{{ sub.state_ut }}</span>
          </div>
          <div class="info-item">
            <label>Role Level</label>
            <span>{{ sub.role || '—' }}</span>
          </div>
          <div class="info-item">
            <label>Status</label>
            <div class="status-row">
              <span :class="`badge badge-${sub.status === 'sent' ? 'delivered' : 'pending'}`">
                <span class="badge-dot"></span>
                {{ sub.status === 'sent' ? 'Delivered' : 'Pending' }}
              </span>
              <span v-if="sub.status === 'sent'" class="sent-time">Sent {{ fmtDate(sub.sent_at) }}</span>
            </div>
          </div>
        </div>
      </div>

      <!-- Demographics & Identity -->
      <div class="card">
        <h2>Demographics & Identity</h2>
        <p style="font-size: 0.85rem; color: #888; margin-bottom: 16px;">
          This information helps understand representation and identify opportunities for inclusion.
        </p>
        <div class="info-grid">
          <div class="info-item">
            <label>Gender Identity</label>
            <span>{{ sub.gender || '—' }}</span>
          </div>
          <div class="info-item" v-if="sub.gender_other">
            <label>Gender (Self-Described)</label>
            <span>{{ sub.gender_other }}</span>
          </div>
          <div class="info-item">
            <label>Person with Disability (PwD)</label>
            <span>{{ sub.is_pwd || '—' }}</span>
          </div>
          <div class="info-item">
            <label>Neurodivergent</label>
            <span>{{ sub.is_neurodivergent || '—' }}</span>
          </div>
          <div class="info-item">
            <label>Underrepresented / Marginalized</label>
            <span>{{ sub.is_marginalized || '—' }}</span>
          </div>
        </div>
      </div>

      <!-- Score Breakdown -->
      <div class="card">
        <h2>Score Breakdown</h2>
        <ScoreTable :data="sub" :dbSections="formSections" />
      </div>

      <!-- Dimension Breakdown & Commentary -->
      <div class="card">
        <div class="card-header-row">
          <div>
            <h2>Dimension Breakdown &amp; Commentary</h2>
            <p v-if="editingScores" class="sub-card-hint">
              Live Preview: <strong>{{ previewOverallAvg }}/20</strong> ({{ previewOverallLevel }})
            </p>
          </div>
          <div class="header-actions">
            <button
              v-if="!editingScores"
              class="btn-secondary-small"
              @click="startEditScores"
              type="button"
            >
              ✏️ Edit Scores
            </button>
            <template v-else>
              <button
                class="btn-secondary-small"
                @click="cancelEditScores"
                :disabled="savingScores"
                type="button"
                style="margin-right: 8px;"
              >
                Cancel
              </button>
              <button
                class="btn-save-inline"
                @click="saveScores"
                :disabled="savingScores"
                type="button"
              >
                {{ savingScores ? 'Saving...' : '💾 Save Scores' }}
              </button>
            </template>
            <span v-if="scoreMsg" :class="`inline-msg msg-${scoreMsgType}`">{{ scoreMsg }}</span>
          </div>
        </div>

        <div v-if="editingScores" class="scores-edit-notice">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <circle cx="12" cy="12" r="10"></circle>
            <line x1="12" y1="16" x2="12" y2="12"></line>
            <line x1="12" y1="8" x2="12.01" y2="8"></line>
          </svg>
          <span>Modify pillar score values (0.00 to 20.00). Overall Weighted NIWI Index and maturity tiers will recalculate automatically upon saving.</span>
        </div>

        <div class="dimension-scorecard-grid">
          <div
            v-for="d in dimensions"
            :key="d.key"
            class="dimension-score-card"
            :class="getScoreClass(editingScores ? editScoresForm[`${d.key}_score`] : sub[`${d.key}_score`])"
          >
            <div class="dim-head">
              <span class="dim-label">{{ d.label }}</span>
              <div v-if="editingScores" class="dim-score-edit-box">
                <input
                  v-model.number="editScoresForm[`${d.key}_score`]"
                  type="number"
                  min="0"
                  max="20"
                  step="0.01"
                  class="dim-inline-input"
                  @input="recalculateEditOverall"
                />
                <span class="dim-max-label">/ 20</span>
              </div>
              <span class="dim-val" v-else-if="sub[`${d.key}_score`] === null || sub[`${d.key}_score`] === 'NA'">N/A</span>
              <span class="dim-val" v-else>{{ sub[`${d.key}_score`] }}/20</span>
            </div>
            <p class="dim-commentary">{{ getCommentary(d.key, editingScores ? editScoresForm[`${d.key}_score`] : sub[`${d.key}_score`]) }}</p>
            <div v-if="sub[`note_${d.key}`] || (sub.answers && sub.answers[`note_${d.key}`])" class="dim-user-note">
              <strong>Respondent Note:</strong> {{ sub[`note_${d.key}`] || sub.answers[`note_${d.key}`] }}
            </div>
          </div>
        </div>
      </div>

      <!-- Email Draft -->
      <div class="card">
        <div class="email-header">
          <h2>Email Draft</h2>
          <span class="email-to">To: {{ sub.email }}</span>
        </div>
        <div v-if="!emailBody && sub.status !== 'sent'" class="email-preparing-banner" style="padding: 12px 16px; background: #FFF9E6; border: 1px solid #FFE082; border-radius: 8px; margin-bottom: 1rem; color: #7A5800; font-size: 13px;">
          ⏳ <strong>Email Draft Preparing:</strong> The email body is being synthesized in the background. Refresh or click Regenerate Draft if needed.
        </div>
        <RichEditor
          v-model="emailBody"
          :readonly="sub.status === 'sent'"
        />
        <div v-if="sub.status !== 'sent'" class="action-row">
          <button class="btn btn-secondary" @click="regenerate" :disabled="regenerating || saving">
            {{ regenerating ? "Regenerating…" : "Regenerate Draft" }}
          </button>
          <button class="btn btn-secondary" @click="save" :disabled="saving || !emailBody">
            {{ saving ? "Saving…" : "Save Changes" }}
          </button>
          <button class="btn btn-lime" @click="send" :disabled="sending || !emailBody" :title="!emailBody ? 'Email body is being prepared' : ''">
            {{ sending ? "Sending…" : "Send Email →" }}
          </button>
        </div>
        <div v-else class="sent-confirm">
          <span class="sent-check">✓</span> Email sent on {{ fmtDate(sub.sent_at) }}
        </div>
        <div v-if="actionMsg" :class="`alert alert-${actionMsgType}`" style="margin-top:0.75rem">{{ actionMsg }}</div>
      </div>

    </template>

    <!-- Reassign Organisation Modal -->
    <div v-if="showReassignModal" class="modal-overlay" @click="closeReassignModal">
      <div class="modal-content reassign-modal" @click.stop>
        <h3>Change Organisation</h3>
        <p style="margin-bottom: 16px; color: #666;">
          Reassign this submission to a different organisation. This will update analytics and reporting.
        </p>
        
        <div style="margin-bottom: 16px;">
          <label style="display: block; margin-bottom: 8px; font-weight: 500;">
            Select Target Organisation:
          </label>
          <select 
            v-model="reassignOrgId" 
            class="org-select"
            :disabled="loadingOrgs"
          >
            <option value="">{{ loadingOrgs ? 'Loading...' : '-- Select Organisation --' }}</option>
            <option 
              v-for="org in availableOrgs" 
              :key="org.id" 
              :value="org.id"
              :disabled="org.id === sub?.organization_id"
            >
              {{ org.name }}{{ org.id === sub?.organization_id ? ' (Current)' : '' }}
            </option>
          </select>
        </div>

        <div style="margin-bottom: 16px;">
          <label style="display: block; margin-bottom: 8px; font-weight: 500;">
            Reason (optional):
          </label>
          <textarea 
            v-model="reassignReason" 
            class="reason-textarea"
            placeholder="Enter reason for reassignment..."
            rows="3"
          ></textarea>
        </div>

        <div v-if="reassignError" class="alert alert-error" style="margin-bottom: 16px;">
          {{ reassignError }}
        </div>

        <div class="modal-actions">
          <button 
            class="btn btn-secondary" 
            @click="closeReassignModal"
            :disabled="reassigning"
          >
            Cancel
          </button>
          <button 
            class="btn btn-lime" 
            @click="confirmReassign"
            :disabled="!reassignOrgId || reassigning"
          >
            {{ reassigning ? 'Reassigning...' : 'Confirm Reassignment' }}
          </button>
        </div>
      </div>
    </div>

    <!-- Custom Modal -->
    <div v-if="modalConfig.show" class="modal-overlay" @click="closeModal">
      <div class="modal-content" @click.stop>
        <h3>{{ modalConfig.title }}</h3>
        <p>{{ modalConfig.message }}</p>
        <div class="modal-actions">
          <button class="btn btn-secondary" @click="closeModal">Cancel</button>
          <button class="btn btn-lime" @click="modalConfig.onConfirm">{{ modalConfig.confirmText }}</button>
        </div>
      </div>
    </div>

  </div>
</template>

<script setup>
import { ref, onMounted, watch } from "vue";
import { useRoute } from "vue-router";
import { getSubmission, saveEmail, sendEmail, regenerateEmail, updateRespondent, updateSubmissionScores, reassignSubmissionOrganisation, getOrganisations } from "../api";
import ScoreTable from "../components/ScoreTable.vue";
import RichEditor from "../components/RichEditor.vue";
import { normalizeEmailHtml } from "../utils/emailHtml.js";
import { formatDateTime as fmtDate } from "../utils/datetime";

const route         = useRoute();
const sub           = ref(null);
const loading       = ref(true);
const error         = ref("");
const emailBody     = ref("");
const saving        = ref(false);
const sending       = ref(false);
const regenerating  = ref(false);
const actionMsg     = ref("");
const actionMsgType = ref("success");
const isInitialLoad = ref(true);
let autoSaveTimeout = null;

// Dynamic sections from Form Builder DB (for Q&A drill-down in ScoreTable)
const formSections = ref(null);

// Edit respondent state
const savingRespondent = ref(false);
const editForm = ref({
  name: "",
  email: "",
  company_name: "",
  contact_number: "",
  designation: ""
});
const originalForm = ref({});
const hasChanges = ref(false);
const editMsg = ref("");
const editMsgType = ref("success");

const modalConfig = ref({
  show: false,
  title: "",
  message: "",
  confirmText: "",
  onConfirm: null
});

// Reassignment state
const showReassignModal = ref(false);
const reassignOrgId = ref("");
const reassignReason = ref("");
const reassigning = ref(false);
const reassignError = ref("");
const availableOrgs = ref([]);
const loadingOrgs = ref(false);

function openModal(title, message, confirmText, onConfirm) {
  modalConfig.value = { show: true, title, message, confirmText, onConfirm };
}

function closeModal() {
  modalConfig.value.show = false;
}

async function openReassignModal() {
  showReassignModal.value = true;
  reassignOrgId.value = "";
  reassignReason.value = "";
  reassignError.value = "";
  
  // Load organisations
  loadingOrgs.value = true;
  try {
    const orgs = await getOrganisations(false);
    // Filter out virtual orgs (they can't be reassignment targets)
    availableOrgs.value = orgs
      .filter(org => !org.is_virtual && !org.is_deleted)
      .sort((a, b) => a.name.localeCompare(b.name));
  } catch (e) {
    reassignError.value = "Failed to load organisations: " + e.message;
  } finally {
    loadingOrgs.value = false;
  }
}

function closeReassignModal() {
  showReassignModal.value = false;
  reassignOrgId.value = "";
  reassignReason.value = "";
  reassignError.value = "";
}

async function confirmReassign() {
  if (!reassignOrgId.value) {
    reassignError.value = "Please select an organisation";
    return;
  }
  
  reassigning.value = true;
  reassignError.value = "";
  
  try {
    const result = await reassignSubmissionOrganisation(
      route.params.id,
      reassignOrgId.value,
      reassignReason.value
    );
    
    // Update local submission data
    sub.value.organization_id = result.new_organization_id;
    
    // Find and update the company_name display if the org name changed
    const targetOrg = availableOrgs.value.find(org => org.id === reassignOrgId.value);
    if (targetOrg) {
      sub.value.company_name = targetOrg.name;
      editForm.value.company_name = targetOrg.name;
      originalForm.value.company_name = targetOrg.name;
    }
    
    closeReassignModal();
    showEditMsg("success", "Submission reassigned successfully");
  } catch (e) {
    reassignError.value = e.message || "Failed to reassign submission";
  } finally {
    reassigning.value = false;
  }
}

onMounted(async () => {
  try {
    // Parallel fetch: submission data + form sections for dynamic Q&A
    const [subData] = await Promise.all([
      getSubmission(route.params.id),
      fetch("/api/form/sections")
        .then(r => r.ok ? r.json() : null)
        .then(data => {
          if (Array.isArray(data) && data.length > 0) {
            // Map DB sections to the shape ScoreTable expects
            formSections.value = data.map(sec => ({
              key: sec.section_code,
              label: sec.title,
              questions: (sec.questions || []).map(q => ({
                field: q.field_name,
                text: q.question_text,
              }))
            }));
          }
        })
        .catch(() => { /* graceful: ScoreTable will use fallback hardcoded sections */ })
    ]);

    sub.value       = subData;
    emailBody.value = normalizeEmailHtml(sub.value.email_body || "");
    
    // Initialize edit form
    editForm.value = {
      name: sub.value.name || "",
      email: sub.value.email || "",
      company_name: sub.value.company_name || "",
      contact_number: sub.value.contact_number || "",
      designation: sub.value.designation || ""
    };
    originalForm.value = { ...editForm.value };
    
    // Prevent watcher from triggering on this initial data population
    setTimeout(() => { isInitialLoad.value = false; }, 100);
  } catch (e) {
    error.value = e.message;
  } finally {
    loading.value = false;
  }
});


watch(emailBody, (newVal) => {
  if (isInitialLoad.value || !sub.value || sub.value.status === 'sent') return;

  saving.value = true;
  actionMsg.value = "";

  if (autoSaveTimeout) clearTimeout(autoSaveTimeout);
  
  autoSaveTimeout = setTimeout(async () => {
    try {
      await saveEmail(route.params.id, newVal);
      showMsg("success", "Auto-saved changes.");
    } catch (e) {
      showMsg("error", "Auto-save failed: " + e.message);
    } finally {
      saving.value = false;
    }
  }, 1500);
});

async function save() {
  saving.value    = true;
  actionMsg.value = "";
  try {
    await saveEmail(route.params.id, emailBody.value);
    showMsg("success", "Changes saved.");
  } catch (e) {
    showMsg("error", e.message);
  } finally {
    saving.value = false;
  }
}

function regenerate() {
  openModal(
    "Regenerate Draft?",
    "This will overwrite your current draft with the default system-generated text. This cannot be undone.",
    "Yes, Regenerate",
    confirmRegenerate
  );
}

async function confirmRegenerate() {
  closeModal();
  regenerating.value = true;
  actionMsg.value = "";
  try {
    const res = await regenerateEmail(route.params.id);
    isInitialLoad.value = true; // prevent autosave trigger on replacement
    emailBody.value = normalizeEmailHtml(res.email_body);
    setTimeout(() => { isInitialLoad.value = false; }, 100);
    showMsg("success", "Draft regenerated successfully.");
  } catch (e) {
    showMsg("error", e.message);
  } finally {
    regenerating.value = false;
  }
}

function send() {
  openModal(
    "Send Email?",
    "Send this email to the respondent? This cannot be undone.",
    "Yes, Send Email",
    confirmSend
  );
}

async function confirmSend() {
  closeModal();
  sending.value   = true;
  actionMsg.value = "";
  try {
    const res         = await sendEmail(route.params.id);
    sub.value.status  = "sent";
    sub.value.sent_at = res.sent_at;
    showMsg("success", `Email sent at ${fmtDate(res.sent_at)}.`);
  } catch (e) {
    showMsg("error", e.message);
  } finally {
    sending.value = false;
  }
}

function showMsg(type, msg) {
  actionMsgType.value = type;
  actionMsg.value     = msg;
}

function onFieldChange() {
  hasChanges.value = JSON.stringify(editForm.value) !== JSON.stringify(originalForm.value);
  editMsg.value = "";
}

async function saveRespondent() {
  if (!hasChanges.value) return;
  
  savingRespondent.value = true;
  editMsg.value = "";
  try {
    await updateRespondent(route.params.id, editForm.value);
    
    // Update local data
    sub.value.name = editForm.value.name;
    sub.value.email = editForm.value.email;
    sub.value.company_name = editForm.value.company_name;
    sub.value.contact_number = editForm.value.contact_number;
    sub.value.designation = editForm.value.designation;
    
    originalForm.value = { ...editForm.value };
    hasChanges.value = false;
    editMsgType.value = "success";
    editMsg.value = "✓ Saved successfully";
    
    setTimeout(() => { editMsg.value = ""; }, 3000);
  } catch (e) {
    editMsgType.value = "error";
    editMsg.value = e.message;
  } finally {
    savingRespondent.value = false;
  }
}

// Edit scores state
const editingScores = ref(false);
const savingScores = ref(false);
const editScoresForm = ref({});
const scoreMsg = ref("");
const scoreMsgType = ref("success");
const previewOverallAvg = ref(0);
const previewOverallLevel = ref("");

function startEditScores() {
  editingScores.value = true;
  scoreMsg.value = "";
  editScoresForm.value = {
    lc_score: sub.value?.lc_score ?? 0,
    ro_score: sub.value?.ro_score ?? 0,
    we_score: sub.value?.we_score ?? 0,
    be_score: sub.value?.be_score ?? 0,
    tm_score: sub.value?.tm_score ?? 0,
    ca_score: sub.value?.ca_score ?? 0,
    pc_score: sub.value?.pc_score ?? 0,
    sp_score: sub.value?.sp_score ?? 0,
  };
  recalculateEditOverall();
}

function cancelEditScores() {
  editingScores.value = false;
  scoreMsg.value = "";
}

function recalculateEditOverall() {
  const vals = Object.values(editScoresForm.value).filter(v => v !== null && v !== undefined && v !== "" && !isNaN(v));
  if (vals.length > 0) {
    const numVals = vals.map(v => parseFloat(v));
    const avg = numVals.reduce((a, b) => a + b, 0) / numVals.length;
    previewOverallAvg.value = Math.round(avg * 100) / 100;
  } else {
    previewOverallAvg.value = 0;
  }
  const r = Math.round(previewOverallAvg.value);
  if (r <= 6) previewOverallLevel.value = "Level 1 — Foundational";
  else if (r <= 14) previewOverallLevel.value = "Level 2 — Early Progress";
  else previewOverallLevel.value = "Level 3 — Developing";
}

async function saveScores() {
  savingScores.value = true;
  scoreMsg.value = "";
  try {
    const payload = {};
    for (const [k, v] of Object.entries(editScoresForm.value)) {
      payload[k] = (v === null || v === "" || v === undefined) ? null : parseFloat(v);
    }
    payload.overall_avg = previewOverallAvg.value;
    payload.overall_level = previewOverallLevel.value;

    const res = await updateSubmissionScores(route.params.id, payload);

    // Update local submission data
    for (const [k, v] of Object.entries(res.scores || payload)) {
      sub.value[k] = v;
    }
    sub.value.overall_avg = res.scores?.overall_avg ?? previewOverallAvg.value;
    sub.value.overall_level = res.scores?.overall_level ?? previewOverallLevel.value;

    editingScores.value = false;
    scoreMsgType.value = "success";
    scoreMsg.value = "✓ Scores updated successfully";
    setTimeout(() => { scoreMsg.value = ""; }, 3500);
  } catch (e) {
    scoreMsgType.value = "error";
    scoreMsg.value = e.message || "Failed to update scores";
  } finally {
    savingScores.value = false;
  }
}

const dimensions = [
  { key: "lc", label: "Leadership & Culture" },
  { key: "ro", label: "Recruitment & Onboarding" },
  { key: "we", label: "Work Environment" },
  { key: "be", label: "Built Environment" },
  { key: "tm", label: "Talent Management" },
  { key: "ca", label: "Communication" },
  { key: "pc", label: "Products & CX" },
  { key: "sp", label: "Suppliers & Procurement" }
];

function getScoreClass(score) {
  if (score === null || score === undefined || score === "NA") return "na-score";
  if (score <= 8) return "low-score";
  if (score <= 14) return "med-score";
  return "high-score";
}

const commentaries = {
  lc: {
    low: "Your leadership has yet to prioritize neuro-inclusion. Initiating sponsor education and drafting basic DEI policy statements is highly recommended.",
    med: "Early culture changes are visible under committed leaders. Establish structured metrics and encourage senior sponsors to serve as public role models.",
    high: "Inclusion is deeply embedded in your culture and values. Maintain this maturity by scaling audit tracking and mentoring other sector peers."
  },
  ro: {
    low: "Job design and recruitment screening pose major neurodivergent barriers. Standardize basic interview adjustments and share questions in advance.",
    med: "Hiring processes offer minor flexibilities but need consistency. Train recruitment staff on neuroinclusive interview models.",
    high: "Highly tailored talent acquisition pipelines attract diverse profiles. Scale strengths-based hiring strategies across all business units."
  },
  we: {
    low: "Employees face high hurdles securing work adjustments. Formalize request frameworks and equip managers to handle cases without bias.",
    med: "Reasonable adjustments are available but inconsistently applied. Focus on manager capability training and feedback capture.",
    high: "Flexible adjustments are fully normalized and proactive. Regularly audit tool options and adjust processes to secure productivity."
  },
  be: {
    low: "Your physical space induces significant sensory load. Conduct workspace sensory audits and establish a designated quiet zone.",
    med: "Some quiet corners and adjustable lights exist. Introduce structured wayfinding and sensory training for space planners.",
    high: "Sensory accessibility guides all office space decisions. Maintain active feedback networks with neurodivergent employees."
  },
  tm: {
    low: "Appraisal patterns heavily restrict neurodivergent career paths. Standardize strengths-based review targets for all departments.",
    med: "Performance metrics are flexible but lack developmental backing. Introduce structured mentorship programs.",
    high: "Promotions and careers center around individual team strengths. Regularly track retention data to secure equal growth opportunity."
  },
  ca: {
    low: "Corporate messaging is filled with complex jargon. Mandate plain language standards and multi-format communications.",
    med: "Some emails use simple layouts, but agendas are rarely shared. Ensure digital tools are tested for user accessibility.",
    high: "All channels strictly employ clear, accessible communications. Keep reviewing new software tools against accessibility guidelines."
  },
  pc: {
    low: "Client channels create accessibility friction. Initiate co-design sessions to remove sensory or navigation difficulties.",
    med: "Minor digital adaptations have resolved simple user issues. Focus on customer service training to handle customer adjustments.",
    high: "Products are designed with complete neuroinclusive focus. Maintain this standard by engaging active product testing groups."
  },
  sp: {
    low: "Supplier choices fail to capture DEI alignments. Insert simple neurodiversity commitment criteria in your standard RFP process.",
    med: "Supplier reviews show early neuroinclusive trends. Formally integrate these audits in vendor review meetings.",
    high: "Your supply chain amplifies strong neuroinclusive practices. Highlight these supplier partnerships to set sector examples."
  }
};

function getCommentary(key, score) {
  if (score === null || score === undefined || score === "NA") return "This section was skipped as it is not applicable to the organisation.";
  if (score <= 8) return commentaries[key].low;
  if (score <= 14) return commentaries[key].med;
  return commentaries[key].high;
}

function showEditMsg(type, msg) {
  editMsgType.value = type;
  editMsg.value = msg;
  setTimeout(() => { editMsg.value = ""; }, 3000);
}
</script>

<style scoped>
.back-btn {
  display: inline-flex; align-items: center; gap: 0.4rem;
  background: none; border: none; cursor: pointer;
  color: #64748B; font-size: 0.875rem; font-weight: 600;
  padding: 0 0 1.25rem; transition: color 0.15s;
  font-family: var(--font-body, 'Geist', 'Inter', sans-serif);
}
.back-btn:hover { color: var(--c-primary-dark, #161057); }

/* Card headings */
h2 {
  font-size: 1.15rem; font-weight: 800; color: var(--c-primary-dark, #161057);
  margin-bottom: 1.25rem; padding-bottom: 0.75rem;
  border-bottom: 1px solid rgba(22, 16, 87, 0.06);
  font-family: 'Fraunces', serif;
  letter-spacing: -0.015em;
}

.card-header-row {
  display: flex; justify-content: space-between; align-items: center;
  margin-bottom: 1.25rem; padding-bottom: 0.75rem;
  border-bottom: 1px solid rgba(22, 16, 87, 0.06);
}

.card-header-row h2 {
  margin: 0; padding: 0; border: none;
}

.header-actions {
  display: flex; align-items: center; gap: 0.75rem;
}

.btn-save-inline {
  padding: 0.5rem 1.2rem; font-size: 0.85rem;
  background: var(--c-accent, #04907C); border: none;
  border-radius: 99px; cursor: pointer;
  font-weight: 700; color: #FFFFFF;
  font-family: var(--font-body, 'Geist', 'Inter', sans-serif);
  transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1);
  box-shadow: 0 2px 8px rgba(4, 144, 124, 0.2);
}

.btn-save-inline:hover:not(:disabled) {
  background: #037A69;
  transform: translateY(-1px);
  box-shadow: 0 4px 14px rgba(4, 144, 124, 0.28);
}

.btn-save-inline:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.inline-msg {
  font-size: 0.8rem;
  font-weight: 600;
  padding: 0.35rem 0.75rem;
  border-radius: 6px;
  font-family: var(--font-body, 'Geist', 'Inter', sans-serif);
}

.msg-success {
  background: #DCFCE7;
  color: #166534;
  border: 1px solid #86EFAC;
}

.msg-error {
  background: #FEE2E2;
  color: #991B1B;
  border: 1px solid #FCA5A5;
}

/* Info grid */
.info-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 0.75rem; }
.info-item {
  border: 1px solid rgba(22, 16, 87, 0.08); border-radius: 12px;
  padding: 0.85rem 1rem; background: var(--c-white, #FFFFFF);
  transition: all 0.15s;
}

.info-item.editable {
  background: #FAFAF8;
}

.info-item.editable:focus-within {
  background: #FFFFFF;
  border-color: var(--c-accent, #04907C);
  box-shadow: 0 0 0 3px rgba(4, 144, 124, 0.12);
}

.info-item label {
  font-size: 0.6875rem; font-weight: 700; color: #64748B;
  display: block; margin-bottom: 0.35rem;
  text-transform: uppercase; letter-spacing: 0.07em;
  font-family: var(--font-body, 'Geist', 'Inter', sans-serif);
}
.info-item span {
  font-size: 0.925rem; font-weight: 500; color: var(--c-primary-dark, #161057);
  font-family: var(--font-body, 'Geist', 'Inter', sans-serif);
}

.inline-edit-input {
  width: 100%;
  border: none;
  background: transparent;
  font-size: 0.925rem;
  font-weight: 500;
  color: var(--c-primary-dark, #161057);
  font-family: var(--font-body, 'Geist', 'Inter', sans-serif);
  padding: 0;
  outline: none;
}

.inline-edit-input::placeholder {
  color: #94A3B8;
}
.status-row { display: flex; align-items: center; gap: 0.6rem; flex-wrap: wrap; }
.sent-time { font-size: 0.8rem; color: #64748B; font-family: var(--font-body, 'Geist', 'Inter', sans-serif); }

/* Email section */
.email-header { display: flex; align-items: baseline; justify-content: space-between; margin-bottom: 1.25rem; padding-bottom: 0.75rem; border-bottom: 1px solid rgba(22, 16, 87, 0.06); }
.email-header h2 { margin: 0; padding: 0; border: none; }
.email-to { font-size: 0.825rem; color: #64748B; font-family: var(--font-body, 'Geist', 'Inter', sans-serif); }

.email-editor {
  width: 100%; min-height: 380px; padding: 1rem 1.25rem;
  border: 1px solid rgba(22, 16, 87, 0.16); border-radius: 12px;
  font-family: 'Geist', 'Inter', sans-serif; font-size: 0.875rem;
  line-height: 1.65; resize: vertical; background: #FAFAF8;
  color: #1E293B; transition: all 0.15s;
  box-sizing: border-box;
}
.email-editor:focus { outline: none; background: #FFFFFF; border-color: var(--c-accent, #04907C); box-shadow: 0 0 0 3px rgba(4, 144, 124, 0.12); }
.email-editor[readonly] { opacity: 0.75; cursor: default; }

.action-row { display: flex; gap: 0.75rem; margin-top: 1.25rem; }

.sent-confirm {
  display: flex; align-items: center; gap: 0.5rem;
  margin-top: 1rem; font-size: 0.875rem; font-weight: 600; color: #166534;
  font-family: var(--font-body, 'Geist', 'Inter', sans-serif);
}
.sent-check {
  width: 24px; height: 24px; background: #DCFCE7; border-radius: 50%;
  display: inline-grid; place-items: center; font-size: 0.75rem; color: #166534;
  border: 1.5px solid #86EFAC;
}

/* Custom Modal Styles */
.modal-overlay {
  position: fixed; top: 0; left: 0; right: 0; bottom: 0;
  background: rgba(15, 23, 42, 0.5);
  display: flex; justify-content: center; align-items: center;
  z-index: 1000; backdrop-filter: blur(4px);
}
.modal-content {
  background: #FFFFFF; border: 1px solid rgba(22, 16, 87, 0.08); border-radius: 16px;
  padding: 2.25rem 2rem; max-width: 480px; width: 90%;
  box-shadow: 0 16px 48px rgba(0,0,0,0.12);
  animation: modalIn 0.2s cubic-bezier(0.16, 1, 0.3, 1);
}
.modal-content h3 {
  font-family: 'Fraunces', serif; font-size: 1.35rem; font-weight: 800;
  color: var(--c-primary-dark, #161057); margin-bottom: 0.75rem;
  letter-spacing: -0.015em;
}
.modal-content p {
  font-family: var(--font-body, 'Geist', 'Inter', sans-serif); font-size: 0.925rem; color: #475569;
  line-height: 1.55; margin-bottom: 1.75rem;
}
.modal-actions {
  display: flex; justify-content: flex-end; gap: 0.75rem;
}

@keyframes modalIn {
  from { opacity: 0; transform: translateY(10px) scale(0.98); }
  to { opacity: 1; transform: translateY(0) scale(1); }
}

.dimension-scorecard-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; }
.dimension-score-card { padding: 18px 20px; border: 1px solid rgba(22, 16, 87, 0.08); border-radius: 14px; margin-bottom: 0; box-shadow: 0 2px 8px rgba(22, 16, 87, 0.02); }
.dim-head { display: flex; justify-content: space-between; font-weight: bold; margin-bottom: 10px; color: var(--c-primary-dark, #161057); }
.dim-label { font-size: 0.9rem; font-family: 'Fraunces', serif; font-weight: 700; }
.dim-val { font-size: 0.9rem; font-weight: 700; }
.dim-commentary { font-size: 0.85rem; line-height: 1.5; color: #475569; }
.dim-user-note {
  margin-top: 0.75rem;
  padding: 0.5rem 0.75rem;
  background: #F1F5F9;
  border-left: 3px solid #04907C;
  border-radius: 4px;
  font-size: 0.8rem;
  color: #1E293B;
  line-height: 1.4;
}
.low-score { background: #FFF5F5; border-color: #FECACA; }
.med-score { background: #FFFBEB; border-color: #FDE68A; }
.high-score { background: #F0FDF4; border-color: #BBF7D0; }
.na-score { background: #F8FAFC; border-color: #E2E8F0; }
.na-score .dim-label, .na-score .dim-val { color: #94A3B8; }
.na-score .dim-commentary { color: #94A3B8; font-style: italic; }

@media (max-width: 680px) {
  .info-grid {
    grid-template-columns: 1fr;
  }
  .dimension-scorecard-grid {
    grid-template-columns: 1fr;
  }
  .card-header-row {
    flex-direction: column;
    align-items: flex-start;
    gap: 10px;
  }
  .header-actions {
    width: 100%;
    justify-content: flex-start;
  }
  .card {
    padding: clamp(14px, 4vw, 20px);
  }
  .modal-content {
    width: 95%;
    padding: 1.5rem 1.25rem;
  }
}

/* Reassignment Modal Styles */
.reassign-modal {
  max-width: 540px;
}

.btn-secondary-small {
  padding: 0.45rem 1rem;
  font-size: 0.8rem;
  background: #FFFFFF;
  border: 1.5px solid rgba(22, 16, 87, 0.12);
  border-radius: 99px;
  cursor: pointer;
  font-weight: 600;
  color: var(--c-primary-dark, #161057);
  font-family: var(--font-body, 'Geist', 'Inter', sans-serif);
  transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1);
}

.btn-secondary-small:hover {
  background: #FAFAF8;
  border-color: var(--c-accent, #04907C);
  color: var(--c-accent, #04907C);
}

.org-select {
  width: 100%;
  padding: 0.75rem 1rem;
  font-size: 0.925rem;
  font-family: var(--font-body, 'Geist', 'Inter', sans-serif);
  border: 1.5px solid rgba(22, 16, 87, 0.12);
  border-radius: 10px;
  background: #FAFAF8;
  color: var(--c-primary-dark, #161057);
  transition: all 0.15s;
  cursor: pointer;
}

.org-select:focus {
  outline: none;
  background: #FFFFFF;
  border-color: var(--c-accent, #04907C);
  box-shadow: 0 0 0 3px rgba(4, 144, 124, 0.12);
}

.org-select:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.reason-textarea {
  width: 100%;
  padding: 0.75rem 1rem;
  font-size: 0.875rem;
  font-family: var(--font-body, 'Geist', 'Inter', sans-serif);
  border: 1.5px solid rgba(22, 16, 87, 0.12);
  border-radius: 10px;
  background: #FAFAF8;
  color: var(--c-primary-dark, #161057);
  transition: all 0.15s;
  resize: vertical;
  line-height: 1.5;
}

.reason-textarea:focus {
  outline: none;
  background: #FFFFFF;
  border-color: var(--c-accent, #04907C);
  box-shadow: 0 0 0 3px rgba(4, 144, 124, 0.12);
}

.reason-textarea::placeholder {
  color: #94A3B8;
}

/* Score Editing Controls */
.sub-card-hint {
  font-size: 0.85rem;
  color: var(--c-accent, #04907C);
  margin-top: 4px;
  font-weight: 600;
}

.scores-edit-notice {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 10px 14px;
  background: #F0FDF4;
  border: 1px solid #BBF7D0;
  border-radius: 8px;
  color: #166534;
  font-size: 0.82rem;
  margin-bottom: 16px;
  font-weight: 500;
}

.dim-score-edit-box {
  display: flex;
  align-items: center;
  gap: 4px;
}

.dim-inline-input {
  width: 72px;
  padding: 4px 8px;
  font-size: 0.95rem;
  font-weight: 700;
  color: var(--c-primary-dark, #161057);
  background: #FFFFFF;
  border: 1.5px solid rgba(22, 16, 87, 0.2);
  border-radius: 6px;
  text-align: right;
  font-family: var(--font-body, inherit);
}

.dim-inline-input:focus {
  outline: none;
  border-color: var(--c-accent, #04907C);
  box-shadow: 0 0 0 3px rgba(4, 144, 124, 0.15);
}

.dim-max-label {
  font-size: 0.82rem;
  font-weight: 600;
  color: #64748B;
}
</style>
