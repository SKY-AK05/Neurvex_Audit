<template>
  <div class="form-page">

    <!-- Success screen -->
    <div v-if="submitted" class="success-wrap">
      <div class="success-box">
        <div class="success-icon">✓</div>
        <h2>Assessment Successfully Submitted</h2>

        <!-- Pathway 2: Invitation Mode (Employee filling for organization) -->
        <template v-if="isInvitationMode">
          <p class="success-lead">Thank you for completing the NIWI (Neuro Inclusion Workplace Index) assessment.</p>
          <p>Your responses will help build a picture of neuro-inclusion across your organisation<span v-if="submittedSnapshot.company_name"> (<strong>{{ submittedSnapshot.company_name }}</strong>)</span>. Leadership will receive a detailed report with inclusion maturity scores, dimension-level insights and actionable recommendations. Following their review, key findings and insights will be shared with employees.</p>
          <div class="success-confidential-note">
            <svg class="lock-svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink: 0;"><rect x="3" y="11" width="18" height="11" rx="2" ry="2"></rect><path d="M7 11V7a5 5 0 0 1 10 0v4"></path></svg>
            Your individual responses remain strictly confidential and are aggregated into overall organizational insights.
          </div>
        </template>

        <!-- Pathway 1: Direct Public Assessment (Self/Organization submission) -->
        <template v-else>
          <p class="success-lead">Thank you for completing the NIWI (Neuro Inclusion Workplace Index) assessment.</p>
          <p>Your responses will help build a picture of neuro-inclusion across your organisation<span v-if="submittedSnapshot.company_name"> (<strong>{{ submittedSnapshot.company_name }}</strong>)</span>. Leadership will receive a detailed report with inclusion maturity scores, dimension-level insights and actionable recommendations. Following their review, key findings and insights will be shared with employees.</p>
          <p v-if="submittedSnapshot.email">Your report summary and insights will be shared with you at <strong>{{ submittedSnapshot.email }}</strong>.</p>
          <div class="success-actions">
            <a href="/" class="btn-success-action">Return to Home</a>
            <a href="https://orchvate.com" target="_blank" rel="noopener" class="btn-success-action btn-outline">Explore Orchvate Solutions &rarr;</a>
          </div>
        </template>
      </div>
    </div>
    <div v-else-if="isLoading && currentStep > 0" class="success-wrap">
      <div class="success-box">
        <div class="loader-spinner"></div>
        <h2>Loading...</h2>
      </div>
    </div>

    <div v-else class="form-inner">
      <!-- Transition Wrapper for Smooth Fades -->
      <transition name="page-fade" mode="out-in">
      
      <!-- Full-Page Centered Animated Intro (Step 0) -->
      <div
        v-if="currentStep === 0"
        key="step-0"
        ref="introStageRef"
        :class="['intro-fullpage', { 'anim-ready': isAnimReady, 'anim-done': isAnimDone }]"
      >
        <!-- 2-Column Full Screen Hero Layout -->
        <div class="intro-hero-layout">
          <!-- Top Branding Row - Logo and Orchvate -->
          <div class="hero-top-branding">
            <div class="hero-badge-wrap">
              <img src="/logonew1.png" alt="NIWI Logo" class="niwi-brand-logo anim-hero-niwi" />
            </div>
            <div class="intro-branding">
              <span class="powered-by-text">Powered by</span>
              <img src="/logo_orchvate.png" alt="Orchvate" class="intro-orchvate-logo" />
            </div>
          </div>

          <!-- Content and Image Grid -->
          <div class="hero-content-wrapper">
            <!-- Left Column: Assessment Details -->
            <div class="intro-hero-left">

            <!-- Invitation Status Banners -->
            <div v-if="isInvitationMode && form.company_name" class="hero-invite-banner anim-hero-p1">
              <span class="invite-banner-icon">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 21h18"></path><path d="M5 21V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v16"></path><path d="M9 9h1"></path><path d="M9 13h1"></path><path d="M9 17h1"></path><path d="M14 9h1"></path><path d="M14 13h1"></path><path d="M14 17h1"></path></svg>
              </span>
              <div class="invite-banner-text">
                Assessment for <strong>{{ form.company_name }}</strong>
                <span class="invite-banner-tag">Verified Invitation</span>
              </div>
            </div>

            <div v-if="isInvitationMode && invitationError" class="hero-invite-error anim-hero-p1">
              <span class="invite-error-icon">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M10.29 3.86L1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"></path><line x1="12" y1="9" x2="12" y2="13"></line><line x1="12" y1="17" x2="12.01" y2="17"></line></svg>
              </span>
              <div class="invite-error-text">
                <strong>Invitation Link Error:</strong> {{ invitationError }}
              </div>
            </div>

            <!-- Phase 3: Main Headline -->
            <h1 class="hero-title anim-hero-headline" @click="onLogoClick">
              Neuro-Inclusive Workplace Index (NIWI) Self-Assessment
            </h1>

            <!-- Phase 4: Staggered Descriptions -->
            <p class="hero-desc anim-hero-p1">
              An estimated 15–20% of people are neurodivergent, including people with autism, ADHD, dyslexia and other neurological differences.
            </p>
            <p class="hero-source-citation">
              Source: Doyle, N. (2020), British Medical Bulletin.
            </p>

            <p class="hero-desc anim-hero-p2">
              The Neuro-Inclusive Workplace Index (NIWI) is a structured self-assessment designed to capture perspectives from across the organisation on its neuroinclusive practices and workplace experience.
            </p>
            <p class="hero-desc anim-hero-p2">
              The collated findings provide an overall maturity index, segment-wise maturity insights and insights across each dimension, helping leaders, HR and DEI teams understand strengths, identify areas for improvement and prioritise opportunities to strengthen neuroinclusion.
            </p>
            <p class="hero-desc anim-hero-p2">
              A detailed organisational report will be shared with Leadership, and following their review, a summary of key findings and insights will be shared with employees.
            </p>

            <div class="hero-highlight-box anim-hero-p3">
              <p class="hero-desc-boxed">
                <strong>NIWI is not a ranking tool.</strong> It is a reflection-based index designed to help organisations understand where they are today and identify priorities for meaningful action.
              </p>
            </div>

            <!-- Time and perspective badges -->
            <div class="hero-info-badges anim-hero-p4">
              <div class="info-badge badge-time">
                <span class="badge-icon">
                  <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 16 14"></polyline></svg>
                </span>
                <span class="badge-text">Approximately 20 minutes</span>
              </div>
              <div class="info-badge badge-perspective">
                <span class="badge-icon">
                  <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"></path><circle cx="9" cy="7" r="4"></circle><path d="M23 21v-2a4 4 0 0 0-3-3.87"></path><path d="M16 3.13a4 4 0 0 1 0 7.75"></path></svg>
                </span>
                <span class="badge-text">Every perspective adds to the picture</span>
              </div>
            </div>

            <p class="hero-note anim-hero-p5">
              <em>Answer based on your organisation's current reality, not intention.</em>
            </p>
          </div>

          <!-- Right Column: Illustration Image -->
          <div class="intro-hero-right anim-hero-visual">
            <div class="clipart-card">
              <img
                src="/images/AI Brain Hub with Flowing Icon Streams.png"
                alt="Neuro-inclusive workplace illustration showing AI brain hub with diverse organizational elements flowing"
                class="niwi-hero-image"
              />
            </div>
            <div class="perspectives-box">
              <div class="perspectives-label">MULTIPLE PERSPECTIVES</div>
              <div class="perspectives-flow">Understand → Prioritise → Act</div>
            </div>
          </div>

          <!-- Phase 4: Next Button (placed after visual on mobile, row 2 col 1 on desktop) -->
          <div class="hero-btn-row anim-hero-cta">
            <button class="btn-next hero-cta-btn" @click="nextStep" type="button">
              Next &rarr;
            </button>
          </div>
          </div>
        </div>
      </div>

      <!-- Why This Matters Page (Step 1) -->
      <div
        v-else-if="currentStep === 1"
        key="step-1"
        class="why-matters-page"
      >
        <!-- Compact Top Header with Logo and Progress -->
        <header class="why-matters-header">
          <div class="why-header-left">
            <img src="/logonew1.png" alt="NIWI" class="why-niwi-logo" />
            <span class="why-niwi-text">Neuro-Inclusive<br/>Workplace Index</span>
          </div>
          <div class="why-header-right">
            <span class="powered-by-label">POWERED BY</span>
            <img src="/logo_orchvate.png" alt="Orchvate" class="orchvate-logo-compact" />
          </div>
        </header>

        <!-- Three Section Layout (Scrollable Body) -->
        <div
          class="why-matters-content"
          ref="whyMattersPageRef"
          @scroll="onPageScroll"
        >
          <!-- Section 1: Why This Matters (Full Width) -->
          <div class="why-section-box section-1">
            <div class="flow-header-area">
              <div class="flow-badge-wrapper">
                <span class="flow-category-tag tag-purple">WHY THIS MATTERS</span>
              </div>
              <h2 class="flow-main-heading">Understanding current realities to drive change</h2>
              <p class="flow-subtitle">NIWI provides structured reflection to evaluate and advance inclusion across the organisation.</p>
            </div>
            <div class="section-1-paragraphs">
              <p class="section-text">
                <strong>Building neuro-inclusive workplaces</strong> is about how inclusion is experienced every day — from recruitment and culture to physical workspaces and technology.
              </p>
              <p class="section-text">
                <strong>Designed for C-suite, HR, DEI, and business leaders</strong>, NIWI translates individual perspectives into clear, objective maturity benchmarks and practical roadmaps.
              </p>
            </div>
          </div>

          <!-- Section 2: What NIWI Helps You Do (Full Width Process Flow UI) -->
          <div class="why-section-box section-2">
            <div class="flow-header-area">
              <div class="flow-badge-wrapper">
                <span class="flow-category-tag tag-teal">WHAT NIWI HELPS YOU DO</span>
              </div>
              <h2 class="flow-main-heading">From organisational insight to focused action</h2>
              <p class="flow-subtitle">NIWI provides an organisational snapshot of strengths, priority areas and actionable insights across 8 dimensions, through a three-step pathway from understanding the current state to driving systemic change.</p>
            </div>

            <div class="process-flow-container">
              <!-- Card 1 (Purple) -->
              <div class="process-flow-card card-purple">
                <div class="flow-card-top">
                  <div class="flow-circle-badge badge-purple">01</div>
                  <h3 class="flow-card-heading">See Current State</h3>
                </div>
                <p class="flow-card-body">Establish an objective baseline from authentic employee and leader experiences.</p>
                <div class="flow-card-accent-bar bar-purple"></div>
              </div>

              <!-- Connector 1 -->
              <div class="flow-connector" aria-hidden="true">
                <div class="connector-line"></div>
                <svg class="connector-arrowhead navy-head" width="18" height="24" viewBox="0 0 18 24" fill="none">
                  <path d="M4 3L13 12L4 21" stroke="#161057" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
                </svg>
              </div>

              <!-- Card 2 (Teal) -->
              <div class="process-flow-card card-teal">
                <div class="flow-card-top">
                  <div class="flow-circle-badge badge-teal">02</div>
                  <h3 class="flow-card-heading">Surface Priorities</h3>
                </div>
                <p class="flow-card-body">Pinpoint strengths, gaps, and high-impact areas across 8 inclusion dimensions.</p>
                <div class="flow-card-accent-bar bar-teal"></div>
              </div>

              <!-- Connector 2 -->
              <div class="flow-connector" aria-hidden="true">
                <div class="connector-line"></div>
                <svg class="connector-arrowhead navy-head" width="18" height="24" viewBox="0 0 18 24" fill="none">
                  <path d="M4 3L13 12L4 21" stroke="#161057" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
                </svg>
              </div>

              <!-- Card 3 (Amber) -->
              <div class="process-flow-card card-amber">
                <div class="flow-card-top">
                  <div class="flow-circle-badge badge-amber">03</div>
                  <h3 class="flow-card-heading">Shape Roadmap</h3>
                </div>
                <p class="flow-card-body">Turn dimension-level insights into targeted actions, shared accountability, and progress.</p>
                <div class="flow-card-accent-bar bar-amber"></div>
              </div>
            </div>

            <!-- Info Badges Row (Pill Bar) -->
            <div class="info-badges-pill-bar">
              <div class="info-pill-item">
                <span class="pill-badge-circle circle-amber">20</span>
                <span class="pill-badge-label">~20 minutes</span>
              </div>
              <div class="info-pill-item">
                <span class="pill-badge-circle circle-amber">08</span>
                <span class="pill-badge-label">8 dimensions</span>
              </div>
              <div class="info-pill-item">
                <span class="pill-badge-circle circle-red">01</span>
                <span class="pill-badge-label">Multiple perspectives. One organisational snapshot</span>
              </div>
            </div>
          </div>

          <!-- Section 3: Why Neuro-Inclusion Matters (Full Width) -->
          <div class="why-section-box section-3">
            <div class="flow-header-area">
              <div class="flow-badge-wrapper">
                <span class="flow-category-tag tag-amber">KEY OUTCOMES</span>
              </div>
              <h2 class="flow-main-heading">Creating lasting impact across the organisation</h2>
              <p class="flow-subtitle">Meaningful inclusion unlocks performance and fosters an environment where diverse talent excels.</p>
            </div>
            <div class="benefits-cards-grid">
              <!-- Benefit 1: Mint -->
              <div class="benefit-card benefit-mint">
                <div class="benefit-icon-badge">
                  <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#161057" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                    <circle cx="12" cy="12" r="4"/>
                    <path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/>
                  </svg>
                </div>
                <h4 class="benefit-title">Unlocks Potential</h4>
                <p class="benefit-text">Taps into diverse problem-solving approaches, cognitive strengths, and fresh thinking.</p>
              </div>

              <!-- Benefit 2: Amber -->
              <div class="benefit-card benefit-amber">
                <div class="benefit-icon-badge">
                  <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#161057" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                    <path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/>
                    <circle cx="9" cy="7" r="4"/>
                    <path d="M23 21v-2a4 4 0 0 0-3-3.87"/>
                    <path d="M16 3.13a4 4 0 0 1 0 7.75"/>
                  </svg>
                </div>
                <h4 class="benefit-title">Stronger Teams</h4>
                <p class="benefit-text">Cultivates psychological safety, collaboration, and higher employee engagement.</p>
              </div>

              <!-- Benefit 3: Blue -->
              <div class="benefit-card benefit-blue">
                <div class="benefit-icon-badge">
                  <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#161057" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                    <line x1="18" y1="20" x2="18" y2="10"/>
                    <line x1="12" y1="20" x2="12" y2="4"/>
                    <line x1="6" y1="20" x2="6" y2="14"/>
                  </svg>
                </div>
                <h4 class="benefit-title">Equitable Opportunities</h4>
                <p class="benefit-text">Removes systemic barriers in hiring, performance assessment, and career progression.</p>
              </div>

              <!-- Benefit 4: Mint -->
              <div class="benefit-card benefit-mint">
                <div class="benefit-icon-badge">
                  <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#161057" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                    <path d="M12 22v-9"/>
                    <path d="M12 13a5 5 0 0 0 5-5c0-3-5-6-5-6s-5 3-5 6a5 5 0 0 0 5 5z"/>
                    <path d="M12 13a5 5 0 0 1-5-5"/>
                  </svg>
                </div>
                <h4 class="benefit-title">Sustainable Impact</h4>
                <p class="benefit-text">Embeds neuro-inclusive practices into organizational DNA for long-term retention and growth.</p>
              </div>
            </div>
          </div>

          <!-- Perspective Note (Rounded Pill Banner) -->
          <div class="perspective-note-pill">
            <div class="perspective-eye-icon" aria-hidden="true">
              <svg width="32" height="32" viewBox="0 0 36 36" fill="none">
                <circle cx="18" cy="18" r="16.5" stroke="#A5B4FC" stroke-width="2.2" fill="#FFFFFF"/>
                <circle cx="21" cy="14" r="5" fill="#161057"/>
              </svg>
            </div>
            <div class="perspective-pill-content">
              <h4 class="perspective-pill-title">Every perspective adds to the picture</h4>
              <p class="perspective-pill-desc">Your candid answers help build an accurate, aggregate understanding of current workplace reality.</p>
            </div>
          </div>

          <!-- Inline Navigation Buttons (visible once user scrolls down to bottom) -->
          <div class="inline-nav-bar">
            <button class="btn-back-compact" @click="currentStep = 0" type="button">← Back</button>
            <div class="step-nav-mid"></div>
            <button class="btn-next-compact" @click="nextStep" type="button">Let's Begin →</button>
          </div>
          <!-- Explicit scroll clearance spacer to ensure buttons are never truncated -->
          <div class="scroll-bottom-clearance" aria-hidden="true"></div>
        </div>
      </div>

      <!-- Step content (Step 2+) with Consistent Header/Footer -->
      <div
        v-else
        key="step-other"
        class="unified-page"
      >
        <!-- Top Header -->
        <header class="why-matters-header">
          <div class="why-header-left" @click="onDevModeClick" style="cursor: pointer;" title="Click 5 times for developer mode">
            <img src="/logonew1.png" alt="NIWI" class="why-niwi-logo" />
            <span class="why-niwi-text">Neuro-Inclusive<br/>Workplace Index</span>
          </div>
          <div class="why-header-right">
            <!-- Save status before Orchvate logo (as user types it loads and saves) -->
            <div v-if="currentStep >= 2" class="header-save-indicator" :class="saveStatus" title="Assessment responses are automatically saved as you type">
              <template v-if="isSaving">
                <span class="save-spinner-icon" aria-hidden="true"></span>
                <span class="save-status-text">Saving…</span>
              </template>
              <template v-else-if="saveStatus === 'saved'">
                <svg class="save-cloud-icon" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
                  <path d="M19 16.9A5 5 0 0 0 18 7h-1.26a8 8 0 1 0-11.62 9"></path>
                  <polyline points="9 13 12 16 16 11"></polyline>
                </svg>
                <span class="save-status-text">Saved</span>
              </template>
              <template v-else-if="saveStatus === 'error'">
                <span class="save-status-text error">Sync failed</span>
              </template>
              <template v-else>
                <svg class="save-cloud-icon idle" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
                  <path d="M19 16.9A5 5 0 0 0 18 7h-1.26a8 8 0 1 0-11.62 9"></path>
                  <polyline points="9 13 12 16 16 11"></polyline>
                </svg>
                <span class="save-status-text idle">Saved</span>
              </template>
            </div>

            <div v-if="currentStep >= 2" class="header-save-divider" aria-hidden="true"></div>

            <span class="powered-by-label">POWERED BY</span>
            <img src="/logo_orchvate.png" alt="Orchvate" class="orchvate-logo-compact" />
          </div>
        </header>

        <!-- Assessment Progress Line & Indicator along the top -->
        <div v-if="currentStep >= 2 && currentStep <= feedbackStepIndex" class="assessment-progress-wrapper" role="progressbar" :aria-valuenow="progressPercent" aria-valuemin="0" aria-valuemax="100">
          <div class="assessment-progress-track">
            <div class="assessment-progress-fill" :style="{ width: progressPercent + '%' }"></div>
          </div>
          <div class="assessment-progress-meta">
            <div class="assessment-progress-left">
              <span class="assessment-progress-step-tag" v-if="currentStep >= 4 && currentStep < feedbackStepIndex">
                Dimension {{ currentStep - 3 }} of {{ visibleSections.length }}
              </span>
              <span class="assessment-progress-text">
                <strong>{{ answeredQuestionsCount }}</strong> of {{ totalAssessmentQuestions }} questions answered
                <span class="remaining-tag" v-if="remainingQuestionsCount > 0">({{ remainingQuestionsCount }} remaining)</span>
                <span class="remaining-tag completed" v-else>— All questions answered!</span>
              </span>
            </div>
            <div class="assessment-progress-right">
              <span class="assessment-progress-badge">{{ progressPercent }}% Complete</span>
            </div>
          </div>
        </div>

        <!-- Main Content Area (Scrollable Body) -->
        <div
          class="unified-content"
          ref="unifiedPageRef"
          @scroll="onPageScroll"
        >
          <div class="unified-card">
            <div v-if="currentStep !== 3" class="step-card-head">
              <div class="step-head-meta">
                <div v-if="currentStep === 2" class="step-tag tag-purple">
                  <span class="step-tag-dot"></span>
                  GETTING STARTED • STEP 01
                </div>
                <div v-else-if="currentStep === feedbackStepIndex" class="step-tag tag-purple">
                  <span class="step-tag-dot"></span>
                  FINAL STEP • OPTIONAL
                </div>
                <div v-else class="step-tag tag-teal">
                  <span class="step-tag-dot"></span>
                  DIMENSION {{ currentStep - 3 }} OF {{ visibleSections.length }}
                </div>
              </div>
              <div class="step-head-row">
                <h1 class="h1-navy" @click="onLogoClick">{{ currentStep === 2 ? 'Tell Us About You' : (currentStep === feedbackStepIndex ? 'Any Suggestions or Thoughts?' : (currentSection?.title || '')) }}</h1>
                <p v-if="currentStep > 3 && currentStep !== feedbackStepIndex" class="step-sub step-sub-inline">Select the answer that best reflects your organisation's current position.</p>
              </div>
              <p v-if="currentStep === 2" class="step-sub">
                The following demographic questions help us understand how neuro-inclusion experiences may vary across groups. Your responses will be analyzed in aggregate and treated confidentially.
              </p>
              <p v-if="currentStep === feedbackStepIndex" class="step-sub">
                Before submitting, please feel free to share any thoughts, workplace observations, or suggestions you have. This step is completely optional.
              </p>
            </div>

            <div ref="questionsScroll" class="questions-scroll">
            <!-- Tell Us About You (Step 2) - Clean Professional Layout -->
            <div v-if="currentStep === 2" class="demographics-form">
              
              <!-- Section 1: About You -->
              <div class="section-card">
                <div class="section-header">
                  <div class="section-number">1</div>
                  <h2 class="section-title">About You</h2>
                </div>
                
                <div class="fields-grid">
                  <!-- Row 1: Name & Organization -->
                  <div class="field-group">
                    <label for="demo_name" class="field-label">Name <span class="optional-label">(Optional)</span></label>
                    <input
                      id="demo_name"
                      v-model="form.name"
                      type="text"
                      class="field-input"
                      :class="{ 'input-error': errors.name }"
                      placeholder="Enter your name"
                    />
                    <span v-if="errors.name" class="error-message">{{ errors.nameMsg }}</span>
                  </div>

                  <div class="field-group">
                    <!-- Method B: Invitation Link (Read-only prefilled) -->
                    <template v-if="isInvitationMode">
                      <label for="demo_company" class="field-label">Organisation Name *</label>
                      <input
                        id="demo_company"
                        :value="form.company_name"
                        type="text"
                        class="field-input field-input-locked"
                        readonly
                        disabled
                      />
                      <span v-if="errors.company_name" class="error-message">{{ errors.company_nameMsg || 'Required' }}</span>
                    </template>

                    <!-- Method A: Direct Access (Text Input) -->
                    <template v-else>
                      <label for="demo_company" class="field-label">Organisation Name *</label>
                      <input
                        id="demo_company"
                        v-model="form.company_name"
                        type="text"
                        class="field-input"
                        :class="{ 'input-error': errors.company_name, 'field-input-locked': isOrgFromLink }"
                        :disabled="isOrgFromLink"
                        :readonly="isOrgFromLink"
                        placeholder="Enter your organisation name"
                      />
                      <span v-if="errors.company_name" class="error-message">
                        {{ errors.company_nameMsg || 'Please enter your organisation name' }}
                      </span>
                    </template>
                  </div>

                  <!-- Row 2: Email & Function -->
                  <div class="field-group">
                    <label for="demo_email" class="field-label">Email ID *</label>
                    <input
                      id="demo_email"
                      v-model="form.email"
                      type="email"
                      class="field-input"
                      :class="{ 'input-error': errors.email }"
                      placeholder="name@company.com"
                      @blur="handleEmailBlur"
                    />
                    <span class="helper-text">Required solely to receive your personalized feedback.</span>
                    <span v-if="errors.email" class="error-message">{{ errors.emailMsg || 'Required' }}</span>
                  </div>

                  <div class="field-group">
                    <label for="demo_function" class="field-label">Which function do you primarily work in? *</label>
                    <AnimatedSelect
                      id="demo_function"
                      v-model="form.function"
                      :options="functionOptions"
                      placeholder="Select your function"
                      :error="!!errors.function"
                      @change="() => {}"
                    />
                    <span v-if="errors.function" class="error-message">{{ errors.functionMsg || 'Please select your function' }}</span>
                  </div>

                  <!-- Conditional: Other Function -->
                  <div v-if="form.function === 'Other'" class="field-group full-width">
                    <label for="demo_function_other" class="field-label">Please specify your function *</label>
                    <input
                      id="demo_function_other"
                      v-model="form.function_other"
                      type="text"
                      class="field-input"
                      :class="{ 'input-error': errors.function_other }"
                      placeholder="Specify your function"
                    />
                    <span v-if="errors.function_other" class="error-message">{{ errors.function_otherMsg }}</span>
                  </div>

                  <!-- Row 3: Country & State -->
                  <div class="field-group">
                    <label for="demo_country" class="field-label">Country of Work Location *</label>
                    <SearchableSelect
                      id="demo_country"
                      v-model="form.country"
                      :options="countryOptions"
                      placeholder="Search and select your country"
                      search-placeholder="Search country..."
                      :error="!!errors.country"
                      @change="onCountryChange"
                    />
                    <span v-if="errors.country" class="error-message">{{ errors.countryMsg }}</span>
                  </div>

                  <div v-if="form.country === 'India'" class="field-group">
                    <label for="demo_state_ut" class="field-label">(If India) Which State or Union Territory are you currently based in? *</label>
                    <SearchableSelect
                      id="demo_state_ut"
                      v-model="form.state_ut"
                      :options="[...indianStates, ...indianUTs]"
                      placeholder="Select your state / union territory"
                      search-placeholder="Search state / union territory..."
                      :error="!!errors.state_ut"
                      @change="() => {}"
                    />
                    <span v-if="errors.state_ut" class="error-message">{{ errors.state_utMsg }}</span>
                  </div>

                  <!-- Row 4: Current Role -->
                  <div class="field-group full-width">
                    <label class="field-label">Which best describes your current role? *</label>
                    <div class="radio-grid" :class="{ 'has-error': errors.role }">
                      <label
                        v-for="r in roleOptions"
                        :key="r"
                        class="radio-option"
                        :class="{ 'radio-selected': form.role === r }"
                      >
                        <input
                          type="radio"
                          name="demo_role"
                          :value="r"
                          v-model="form.role"
                          class="radio-input"
                        />
                        <span class="radio-circle"></span>
                        <span class="radio-text">{{ r }}</span>
                      </label>
                    </div>
                    <span v-if="errors.role" class="error-message">{{ errors.roleMsg }}</span>
                  </div>
                </div>
              </div>

              <!-- Section 2: Inclusion & Identity -->
              <div class="section-card">
                <div class="section-header">
                  <div class="section-number">2</div>
                  <h2 class="section-title">Inclusion & Identity</h2>
                </div>
                
                <p class="section-description">
                  The following questions help us understand representation and identify opportunities to improve accessibility, inclusion, and belonging. Responses will be analyzed in aggregate and treated confidentially.
                </p>

                <div class="questions-container">
                  <!-- Gender Identity -->
                  <div class="question-block">
                    <label class="field-label">How do you describe your gender identity? *</label>
                    <div class="radio-grid" :class="{ 'has-error': errors.gender }">
                      <label
                        v-for="g in genderOptions"
                        :key="g"
                        class="radio-option"
                        :class="{ 'radio-selected': form.gender === g }"
                      >
                        <input
                          type="radio"
                          name="demo_gender"
                          :value="g"
                          v-model="form.gender"
                          class="radio-input"
                        />
                        <span class="radio-circle"></span>
                        <span class="radio-text">{{ g }}</span>
                      </label>
                    </div>
                    <span v-if="errors.gender" class="error-message">{{ errors.genderMsg }}</span>

                    <div v-if="form.gender === 'Other gender identity'" class="field-group mt-3">
                      <input
                        id="demo_gender_other"
                        v-model="form.gender_other"
                        type="text"
                        class="field-input"
                        placeholder="Self-describe (optional)"
                      />
                    </div>
                  </div>

                  <!-- Person with Disability -->
                  <div class="question-block">
                    <label class="field-label">Do you identify as a Person with Disability (PwD)? *</label>
                    <div class="radio-grid radio-grid-compact" :class="{ 'has-error': errors.is_pwd }">
                      <label
                        v-for="opt in pwdOptions"
                        :key="opt"
                        class="radio-option"
                        :class="{ 'radio-selected': form.is_pwd === opt }"
                      >
                        <input
                          type="radio"
                          name="demo_pwd"
                          :value="opt"
                          v-model="form.is_pwd"
                          class="radio-input"
                        />
                        <span class="radio-circle"></span>
                        <span class="radio-text">{{ opt }}</span>
                      </label>
                    </div>
                    <span v-if="errors.is_pwd" class="error-message">{{ errors.is_pwdMsg }}</span>
                  </div>

                  <!-- Neurodivergent -->
                  <div class="question-block">
                    <label class="field-label">Do you identify as neurodivergent? *</label>
                    <p class="question-helper">
                      Neurodivergent may include ADHD, autism, dyslexia, dyspraxia, and other cognitive or neurological differences, whether formally diagnosed or self-identified.
                    </p>
                    <div class="radio-grid" :class="{ 'has-error': errors.is_neurodivergent }">
                      <label
                        v-for="opt in neurodivergentOptions"
                        :key="opt"
                        class="radio-option"
                        :class="{ 'radio-selected': form.is_neurodivergent === opt }"
                      >
                        <input
                          type="radio"
                          name="demo_nd"
                          :value="opt"
                          v-model="form.is_neurodivergent"
                          class="radio-input"
                        />
                        <span class="radio-circle"></span>
                        <span class="radio-text">{{ opt }}</span>
                      </label>
                    </div>
                    <span v-if="errors.is_neurodivergent" class="error-message">{{ errors.is_neurodivergentMsg }}</span>
                  </div>

                  <!-- Underrepresented / Marginalized -->
                  <div class="question-block">
                    <label class="field-label">Do you identify as belonging to a community that has historically experienced underrepresentation or exclusion? *</label>
                    <p class="question-helper">
                      This may relate to socioeconomic background, ethnicity, religion, caste, sexual orientation, gender identity, or other aspects of identity or background.
                    </p>
                    <div class="radio-grid radio-grid-compact" :class="{ 'has-error': errors.is_marginalized }">
                      <label
                        v-for="opt in marginalizedOptions"
                        :key="opt"
                        class="radio-option"
                        :class="{ 'radio-selected': form.is_marginalized === opt }"
                      >
                        <input
                          type="radio"
                          name="demo_marg"
                          :value="opt"
                          v-model="form.is_marginalized"
                          class="radio-input"
                        />
                        <span class="radio-circle"></span>
                        <span class="radio-text">{{ opt }}</span>
                      </label>
                    </div>
                    <span v-if="errors.is_marginalized" class="error-message">{{ errors.is_marginalizedMsg }}</span>
                  </div>

                  <!-- Consent Checkbox -->
                  <div class="consent-block">
                    <label class="consent-label">
                      <input type="checkbox" id="gdpr_consent" v-model="form.consent_given" class="consent-checkbox" :class="{ 'checkbox-error': errors.consent_given }" />
                      <span class="consent-text">I consent to the collection and processing of the information I provide as part of the NIWI assessment, in accordance with the <a href="https://www.orchvate.com/Privacy_Policy.html" target="_blank" rel="noopener noreferrer" class="consent-privacy-link" @click.stop>Privacy Policy</a>. *</span>
                    </label>
                    <span v-if="errors.consent_given" class="error-message">You must provide consent to proceed.</span>
                  </div>
                </div>
              </div>

            </div>

            <!-- Instructions screen (step 3) -->
            <div v-else-if="currentStep === 3" class="instructions-screen">
              <div class="instr-layout">
                <!-- Left: Guide card -->
                <div class="instr-left-card">
                  <h2 class="instr-card-title">Before you begin</h2>
                  <p class="instr-card-subtitle">Here's what to expect before you begin the assessment.</p>

                  <div class="instr-points-list">
                    <div class="instr-point-item">
                      <div class="instr-point-icon">
                        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                          <circle cx="12" cy="12" r="10"></circle>
                          <polyline points="12 6 12 12 16 14"></polyline>
                        </svg>
                      </div>
                      <p class="instr-point-text">
                        This should take approximately <strong>20 minutes</strong> to complete.
                      </p>
                    </div>

                    <div class="instr-point-divider"></div>

                    <div class="instr-point-item">
                      <div class="instr-point-icon">
                        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                          <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path>
                          <polyline points="14 2 14 8 20 8"></polyline>
                          <line x1="16" y1="13" x2="8" y2="13"></line>
                          <line x1="16" y1="17" x2="8" y2="17"></line>
                          <polyline points="10 9 9 9 8 9"></polyline>
                        </svg>
                      </div>
                      <p class="instr-point-text">
                        The questionnaire covers up to <strong>8 key segments</strong>, each with <strong>5 statements</strong>.
                      </p>
                    </div>

                    <div class="instr-point-divider"></div>

                    <div class="instr-point-item">
                      <div class="instr-point-icon">
                        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                          <path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"></path>
                          <circle cx="9" cy="7" r="4"></circle>
                          <path d="M23 21v-2a4 4 0 0 0-3-3.87"></path>
                          <path d="M16 3.13a4 4 0 0 1 0 7.75"></path>
                        </svg>
                      </div>
                      <p class="instr-point-text">
                        Please read each statement carefully and choose the option that best reflects your <strong>current reality</strong> rather than intention.
                      </p>
                    </div>

                    <div class="instr-point-divider"></div>

                    <div class="instr-point-item">
                      <div class="instr-point-icon">
                        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                          <rect x="2" y="7" width="20" height="14" rx="2" ry="2"></rect>
                          <path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"></path>
                        </svg>
                      </div>
                      <p class="instr-point-text">
                        For multi-site organisations, answer based on the practices you are aware of across the organisation. If you are not familiar with practices at other sites, base your response on your own site.
                      </p>
                    </div>
                  </div>

                  <!-- Example response options box -->
                  <div class="instr-example-box">
                    <span class="instr-example-label">How to respond</span>
                    <p class="instr-respond-sub">For each statement, select the option that best reflects your organisation today:</p>
                    <div class="instr-criteria-list">
                      <div class="instr-criteria-item">
                        <span class="instr-opt-badge opt-yes">Yes</span>
                        <span class="instr-criteria-desc">All or most aspects are consistently in place.</span>
                      </div>
                      <div class="instr-criteria-item">
                        <span class="instr-opt-badge opt-partially">Partially</span>
                        <span class="instr-criteria-desc">Some aspects are in place, or they are not consistently applied.</span>
                      </div>
                      <div class="instr-criteria-item">
                        <span class="instr-opt-badge opt-no">No</span>
                        <span class="instr-criteria-desc">Few or none of the aspects are in place.</span>
                      </div>
                      <div class="instr-criteria-item">
                        <span class="instr-opt-badge opt-not-sure">Not sure</span>
                        <span class="instr-criteria-desc">I don't have enough visibility to assess this.</span>
                      </div>
                    </div>
                    <div class="instr-privacy-note">
                      <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                        <rect x="3" y="11" width="18" height="11" rx="2" ry="2"></rect>
                        <path d="M7 11V7a5 5 0 0 1 10 0v4"></path>
                      </svg>
                      <span>Your responses will only include details that you choose to share.</span>
                    </div>
                  </div>

                  <!-- Decorative background botanical element -->
                  <div class="instr-botanical-bg" aria-hidden="true">
                    <svg viewBox="0 0 200 200" fill="none" xmlns="http://www.w3.org/2000/svg">
                      <path d="M140 200C140 140 180 110 200 100C170 140 180 180 140 200Z" fill="#04907C" fill-opacity="0.12"/>
                      <path d="M110 200C110 130 160 90 190 70C150 120 160 170 110 200Z" fill="#04907C" fill-opacity="0.08"/>
                      <path d="M80 200C80 150 120 120 150 100C120 150 130 180 80 200Z" fill="#04907C" fill-opacity="0.05"/>
                    </svg>
                  </div>
                </div>

                <!-- Right: section descriptions -->
                <div class="instr-right">
                  <div class="instr-right-header">
                    <div class="instr-right-header-left">
                      <span class="instr-right-badge">WHAT EACH SEGMENT COVERS</span>
                      <h3 class="instr-right-title">The Segments Covered</h3>
                      <p class="instr-right-meta">
                        The assessment is organised into 8 key segments, each with 5 statements covering different aspects of neuro-inclusion in the workplace.
                      </p>
                    </div>
                  </div>

                  <div class="instr-desc-grid">
                    <div v-for="(s, i) in sections" :key="s.id" class="instr-segment-card">
                      <div class="instr-seg-badge">{{ String(i + 1).padStart(2, '0') }}</div>
                      <div class="instr-seg-content">
                        <h4 class="instr-seg-title">{{ s.title }}</h4>
                        <p class="instr-seg-summary">{{ s.summary }}</p>
                      </div>
                    </div>
                  </div>
                </div>
              </div>
            </div>

            <!-- Optional Suggestions & Feedback Step -->
            <div v-else-if="currentStep === feedbackStepIndex" class="feedback-form">
              <div class="feedback-card">
                <label for="user_suggestions" class="feedback-label">
                  Your Suggestions or Feedback <span class="optional-label">(Optional)</span>
                </label>
                <p class="feedback-hint">
                  Is there anything specific you would like to tell us about your organisation's neuro-inclusion practices, your workplace experiences, or ideas for improvement?
                </p>
                <textarea
                  id="user_suggestions"
                  v-model="form.suggestions"
                  class="feedback-textarea"
                  placeholder="Share any thoughts, observations, or suggestions here..."
                  maxlength="1500"
                  rows="6"
                ></textarea>
                <div class="feedback-char-count">
                  {{ (form.suggestions || '').length }} / 1500 characters
                </div>
              </div>
            </div>

            <!-- Section questions (step 3+) -->
            <div v-else class="questions-list">
              <div v-if="currentSection.liner" class="section-liner">
                {{ currentSection.liner }}
              </div>

              <!-- Supplier definition banner for Section 8 -->
              <div v-if="currentSection.id === 'sp'" class="supplier-definition-banner">
                <strong>Suppliers</strong> refer to external individuals or organisations that provide products or services to your organisation, including consultants, freelancers, technology providers, agencies, service providers and contractors.
              </div>

              <!-- Leading gating question (Sections 4 & 8) -->
              <div v-if="currentSection.gatingQuestion && form[currentSection.gatingField] !== 'Yes'" class="q-block gating-block leading-gating-block">
                <div class="gating-eligibility-label">Section Eligibility</div>
                <p class="q-text"><strong>{{ currentSection.gatingQuestion }}</strong></p>
                <div class="options" role="radiogroup" :aria-label="currentSection.gatingQuestion">
                  <button
                    v-for="(gOpt, gIdx) in ['Yes', 'No']"
                    :key="gOpt"
                    type="button"
                    role="radio"
                    :aria-checked="form[currentSection.gatingField] === gOpt"
                    :tabindex="form[currentSection.gatingField] === gOpt || (!form[currentSection.gatingField] && gIdx === 0) ? 0 : -1"
                    :class="['opt-btn', form[currentSection.gatingField] === gOpt ? 'selected' : '']"
                    @click="form[currentSection.gatingField] = gOpt"
                    @keydown.space.prevent="form[currentSection.gatingField] = gOpt"
                    @keydown.enter.prevent="form[currentSection.gatingField] = gOpt"
                    @keydown="handleRadioKeydown($event, currentSection.gatingField, ['Yes', 'No'])"
                  >
                    <span v-if="form[currentSection.gatingField] === gOpt" class="radio-indicator" aria-hidden="true">✓</span>
                    <span>{{ gOpt }}</span>
                  </button>
                </div>
                <p class="gating-guidance">If a context exists—even occasionally—the question is applicable. Please answer based on how these environments are typically experienced, not how often they are used.</p>
                <span v-if="errors[currentSection.gatingField]" class="field-err">Please select an answer</span>
              </div>

              <!-- Gating answered Yes: show compact confirmed badge so user can still change -->
              <div v-if="currentSection.gatingQuestion && form[currentSection.gatingField] === 'Yes'" class="gating-confirmed-badge">
                <span class="gating-confirmed-check">✓</span>
                <span class="gating-confirmed-text">{{ currentSection.gatingQuestion }}</span>
                <button type="button" class="gating-change-btn" @click="form[currentSection.gatingField] = ''">Change</button>
              </div>

              <!-- Section skipped notice -->
              <div v-if="currentSection.gatingQuestion && form[currentSection.gatingField] === 'No'" class="section-skipped-notice">
                <div class="skipped-notice-icon">⊘</div>
                <div>
                  <span class="skipped-heading">This section is not applicable to your organisation.</span>
                  <p>You can safely skip this section. Please click <strong>Next</strong> to continue.</p>
                </div>
              </div>

              <!-- Questions — only shown when gating is passed or section has no gating -->
              <template v-if="!currentSection?.gatingQuestion || form[currentSection.gatingField] === 'Yes'">
                <div v-for="(q, qi) in (currentSection?.questions || [])" :key="q.field" class="q-block" v-show="!q.depends_on_field || form[q.depends_on_field] === q.depends_on_value">
                  <div class="q-header-row">
                    <span class="q-number">Q{{ (currentStep - 4) * 5 + qi + 1 }}</span>
                    <span class="q-short">{{ q.short }}</span>
                  </div>
                  <p class="q-text">{{ q.text }}</p>
                  <p v-if="q.field === 'q37' || q.liner" class="q-helper-liner">
                    {{ q.liner || (q.field === 'q37' ? 'Select N/A if your organisation does not have a physical customer-facing environment.' : '') }}
                  </p>
                  <div class="options" role="radiogroup" :aria-label="`Question ${(currentStep - 4) * 5 + qi + 1}: ${q.short}`">
                    <button
                      v-for="(opt, optIdx) in (q.field === 'q37' ? [...options, 'N/A'] : options)" :key="opt"
                      type="button"
                      role="radio"
                      :aria-checked="form[q.field] === opt"
                      :tabindex="form[q.field] === opt || (!form[q.field] && optIdx === 0) ? 0 : -1"
                      :class="['opt-btn', form[q.field] === opt ? 'selected' : '']"
                      @click="form[q.field] = opt"
                      @keydown.space.prevent="form[q.field] = opt"
                      @keydown.enter.prevent="form[q.field] = opt"
                      @keydown="handleRadioKeydown($event, q.field, q.field === 'q37' ? [...options, 'N/A'] : options)"
                    >
                      <span v-if="form[q.field] === opt" class="radio-indicator" aria-hidden="true">✓</span>
                      <span>{{ opt }}</span>
                    </button>
                  </div>
                  <span v-if="errors[q.field]" class="field-err">Please select an answer</span>
                </div>

                <!-- Optional Dimension Comments / Context Block -->
                <div v-if="currentSection" class="dimension-comment-block">
                  <label :for="`note_${currentSection.id}`" class="dimension-comment-label">
                    Anything you would like to add about your responses in this section? <span class="optional-tag">Optional</span>
                  </label>
                  <p class="dimension-comment-hint">
                    Please feel free to share any context, examples, comments or anything else that may help us better understand your responses in this dimension.
                  </p>
                  <textarea
                    :id="`note_${currentSection.id}`"
                    v-model="form[`note_${currentSection.id}`]"
                    class="dimension-comment-textarea"
                    placeholder="Enter any dimension-specific comments here..."
                    maxlength="1000"
                    rows="3"
                  ></textarea>
                  <div class="dimension-comment-char-count">
                    {{ (form[`note_${currentSection.id}`] || '').length }} / 1000 characters
                  </div>
                </div>
              </template>
            </div><!-- end questions-list -->

            <!-- Submit Error Banner -->
            <div v-if="submitError" class="submit-error-banner" role="alert">
              {{ submitError }}
            </div>

            <!-- Inline Navigation Buttons (at end of question content, visible once user scrolls down) -->
            <div class="inline-nav-bar">
              <button v-if="currentStep > 0" class="btn-back-compact" @click="prevStep" type="button">← Back</button>
              <div v-else></div>

              <div class="step-nav-mid">
                <SaveContinueButton v-if="currentStep >= 2" :onSave="handleManualSave" />
              </div>

              <button
                v-if="currentStep < feedbackStepIndex"
                class="btn-next-compact"
                @click="nextStep"
                type="button"
              >
                {{ currentStep === 3 ? "Let's Begin →" : 'Next →' }}
              </button>
              <button
                v-else
                class="btn-submit"
                @click="submit"
                :disabled="submitting"
                type="button"
              >
                {{ submitting ? 'Submitting…' : 'Submit Assessment ✓' }}
              </button>
            </div>
            <!-- Explicit scroll clearance spacer to ensure buttons are never truncated -->
            <div class="scroll-bottom-clearance" aria-hidden="true"></div>
            </div><!-- end questions-scroll -->
          </div><!-- end unified-card -->
        </div><!-- end unified-content -->
      </div><!-- end unified-page -->

      </transition>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, computed, watch, nextTick, onMounted } from "vue";
import { useRouter, useRoute } from "vue-router";
import { submitAudit, validateInvitation, resolveAssessmentLink, resolveLegacyOrgLink, validateCorporateEmail, getSubmissionStatus } from "../api";
import { useDraftSaving } from "../composables/useDraftSaving";
import SaveContinueButton from "../components/SaveContinueButton.vue";
import SearchableSelect from "../components/SearchableSelect.vue";
import AnimatedSelect from "../components/AnimatedSelect.vue";
import { COUNTRIES, INDIAN_STATES, INDIAN_UTS } from "../utils/geoData";
import { DEFAULT_SECTIONS } from "../utils/defaultSections";

const router = useRouter();
const route = useRoute();

// Dual Assessment Entry State
const isInvitationMode = ref(false);
const invitationLoading = ref(false);
const invitationError = ref("");
const invitationDetails = ref(null);
const availableOrgs = ref([]);
const loadingOrgs = ref(false);
const isOrgFromLink = ref(false); // Track if org came from query parameter

// Organisation input - simplified (no real-time validation)
function onOrganisationSelect() {
  const chosen = availableOrgs.value.find(o => o.id === form.organization_id);
  if (chosen) {
    form.company_name = chosen.name;
    errors.organization_id = false;
    errors.company_name = false;
  }
}

// ── Developer mode: click NIWI logo 5 times within 3 seconds to auto-fill ──
const devClickCount = ref(0);
let devClickTimer = null;
function onDevModeClick() {
  devClickCount.value++;
  clearTimeout(devClickTimer);
  if (devClickCount.value >= 5) {
    devClickCount.value = 0;
    autoFillTestData();
    alert('✅ Developer Mode: All fields auto-filled!');
    return;
  }
  devClickTimer = setTimeout(() => { devClickCount.value = 0; }, 3000);
}

// ── Secret admin access: click logo 10 times within 4 seconds ──
const logoClickCount = ref(0);
let logoClickTimer = null;
function onLogoClick() {
  logoClickCount.value++;
  clearTimeout(logoClickTimer);
  if (logoClickCount.value >= 10) {
    logoClickCount.value = 0;
    router.push("/GPadmin");
    return;
  }
  logoClickTimer = setTimeout(() => { logoClickCount.value = 0; }, 4000);
}

const submitted       = ref(false);
const submittedSnapshot = reactive({ company_name: "", email: "" });
const asyncStatus     = ref("PENDING");
const submitting      = ref(false);
const submitError     = ref("");
const idempotencyKey  = ref("");
const currentStep     = ref(0);
const showMobileInfo  = ref(false);
const questionsScroll = ref(null);
const errors      = reactive({});
const options     = ["Yes", "Partially", "No", "Not Sure"];

// ── Universal Scroll-Activated Bottom Navigation Drawer ──
const isDrawerVisible = ref(false);
const whyMattersPageRef = ref(null);
const unifiedPageRef = ref(null);

function checkScrollBottom(el) {
  if (!el) return;
  const { scrollTop, scrollHeight, clientHeight } = el;
  // If the page content is not tall enough to require scrolling (fits within viewport)
  if (scrollHeight <= clientHeight + 40) {
    isDrawerVisible.value = true;
    return;
  }
  // Reveal drawer as soon as user scrolls down (> 40px) or reaches the bottom area
  isDrawerVisible.value = (scrollTop > 40 || scrollTop + clientHeight >= scrollHeight - 200);
}

function onPageScroll(e) {
  checkScrollBottom(e.target);
}

let scrollResizeObserver = null;
function attachScrollObserver(el) {
  if (scrollResizeObserver) {
    scrollResizeObserver.disconnect();
    scrollResizeObserver = null;
  }
  if (!el || typeof ResizeObserver === 'undefined') return;
  scrollResizeObserver = new ResizeObserver(() => {
    checkScrollBottom(el);
  });
  scrollResizeObserver.observe(el);
  const content = el.querySelector('.why-matters-content, .unified-content');
  if (content) {
    scrollResizeObserver.observe(content);
  }
}

// ── Cinematic Welcome Animation ──
const welcomePillRef = ref(null);
const introStageRef = ref(null);
const isAnimReady = ref(false);
const isAnimDone = ref(false);

function setupWelcomeAnimation() {
  const prefersReduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const alreadyPlayed = sessionStorage.getItem('niwi_welcome_animated') === '1';

  if (prefersReduced || alreadyPlayed) {
    isAnimDone.value = true;
    return;
  }

  nextTick(() => {
    if (!welcomePillRef.value || !introStageRef.value) {
      isAnimDone.value = true;
      return;
    }

    const rect = welcomePillRef.value.getBoundingClientRect();
    const cx = window.innerWidth / 2;
    const cy = window.innerHeight / 2;
    const px = rect.left + rect.width / 2;
    const py = rect.top + rect.height / 2;
    const deltaX = cx - px;
    const deltaY = cy - py;

    introStageRef.value.style.setProperty('--start-x', `${deltaX}px`);
    introStageRef.value.style.setProperty('--start-y', `${deltaY}px`);

    isAnimReady.value = true;
    sessionStorage.setItem('niwi_welcome_animated', '1');

    setTimeout(() => {
      isAnimDone.value = true;
    }, 3200);
  });
}

const step0Panel = {
  icon: "✦",
  tag: "Welcome",
  title: "Neuro-Inclusive Workplace Index (NIWI) Self-Assessment",
  summary: "An estimated 15–20% of people are neurodivergent, including people with autism, ADHD, dyslexia and other neurological differences.",
  why: "The Neuro-Inclusive Workplace Index (NIWI) is a structured self-assessment designed to help C-suite, HR, and DEI leaders understand and strengthen their organisation's approach to neuro-inclusion. It covers key segments across the employee lifecycle and customer experience, providing a holistic view of current practices.\n\nNIWI is not a ranking tool, but a reflection-based index to help organisations understand where they are in their neuro-inclusion journey.",
  points: [
    "Building neuro-inclusive workplaces is not just about policy, but about how inclusion is experienced every day. Understanding current realities is the first step towards creating meaningful and sustainable change.",
  ],
  tip: "This should take approximately 20 minutes to complete. The questionnaire is organised into 8 key segments, each with 5 statements. Please read each statement carefully and choose the option that best reflects your current reality (rather than intention). Your responses will only include details that you choose to share.",
};

const sections = ref(DEFAULT_SECTIONS);
const isLoading = ref(false);

const visibleSections = computed(() => sections.value);

const feedbackStepIndex = computed(() => visibleSections.value.length + 4);
const totalSteps = computed(() => visibleSections.value.length + 5);
const currentSection = computed(() => {
  if (currentStep.value >= 4 && currentStep.value < feedbackStepIndex.value) {
    return visibleSections.value[currentStep.value - 4];
  }
  return null;
});
const progressPct    = computed(() => ((currentStep.value) / (totalSteps.value - 1)) * 100);

const progressSteps = computed(() => [
  { id: "welcome", short: "Welcome",          label: "What is NIWI?" },
  { id: "why",     short: "Why This Matters", label: "Why This Matters" },
  { id: "start",   short: "About You",        label: "Tell Us About You" },
  { id: "intro",   short: "Before You Begin", label: "Before You Begin" },
  ...visibleSections.value.map((s) => ({
    id: s.id,
    short: s.title,
    label: s.title,
  })),
  { id: "suggestions", short: "Suggestions", label: "Suggestions & Feedback" }
]);

const progressPhase = computed(() => {
  if (currentStep.value === 0) return "What is NIWI?";
  if (currentStep.value === 1) return "Why This Matters";
  if (currentStep.value === 2) return "Tell Us About You";
  if (currentStep.value === 3) return "Before You Begin";
  if (currentStep.value === feedbackStepIndex.value) return "Suggestions & Feedback (Optional)";
  if (!currentSection.value) return "";
  return `Section ${currentStep.value - 3} — ${currentSection.value.title}`;
});

const currentPanel = computed(() => {
  if (currentStep.value === 0) return step0Panel;
  if (currentStep.value === 1) return step0Panel; // why this matters reuses welcome panel
  if (currentStep.value === 2) return step0Panel;
  if (currentStep.value === 3) return step0Panel; // reuse welcome panel on instructions screen
  if (currentStep.value === feedbackStepIndex.value) {
    return {
      icon: "✦",
      tag: "Final Step • Optional",
      title: "Suggestions & Feedback",
      summary: "Your voice matters. Share any additional observations, insights, or suggestions to help build a more comprehensive and actionable inclusion roadmap.",
      why: "Qualitative insights often highlight practical barriers or innovative initiatives that structured questions may not capture.",
      points: [
        "Completely optional and confidential",
        "Helps tailor actionable recommendations",
        "Enriches the organization's collective intelligence"
      ],
      tip: "Feel free to highlight specific practices, workplace adjustments, or ideas for improving neuro-inclusion in your workplace."
    };
  }
  const s = currentSection.value;
  if (!s) return {};
  return {
    icon: s.icon,
    tag: `Section ${currentStep.value - 3} of ${visibleSections.value.length}`,
    title: s.title,
    summary: s.summary,
    why: s.why,
    points: s.points,
    tip: s.tip,
  };
});

const activeQuestions = computed(() => {
  if (!currentSection.value) return [];
  return currentSection.value.questions.filter(q => !q.depends_on_field || form[q.depends_on_field] === q.depends_on_value);
});

const sectionAnsweredCount = computed(() => {
  if (currentStep.value <= 2 || !currentSection.value) return 0;
  return activeQuestions.value.filter(q => form[q.field]).length;
});

const sectionProgressPct = computed(() => {
  if (currentStep.value <= 2 || !currentSection.value) return 0;
  const total = activeQuestions.value.length;
  if (total === 0) return 0;
  return (sectionAnsweredCount.value / total) * 100;
});

function goToStep(i) {
  if (i <= currentStep.value) {
    currentStep.value = i;
    scrollToPageTop();
  }
}

function scrollToPageTop() {
  if (document.activeElement && typeof document.activeElement.blur === 'function') {
    document.activeElement.blur();
  }
  const el = currentStep.value === 0 ? introStageRef.value : (currentStep.value === 1 ? whyMattersPageRef.value : unifiedPageRef.value);
  if (el) {
    el.scrollTop = 0;
    try {
      el.scrollTo({ top: 0, left: 0, behavior: 'instant' });
    } catch (e) {
      el.scrollTop = 0;
    }
  }
  if (questionsScroll.value) {
    questionsScroll.value.scrollTop = 0;
    try {
      questionsScroll.value.scrollTo({ top: 0, left: 0, behavior: 'instant' });
    } catch (e) {}
  }
  window.scrollTo({ top: 0, left: 0, behavior: 'instant' });
  if (document.documentElement) document.documentElement.scrollTop = 0;
  if (document.body) document.body.scrollTop = 0;
}

watch(currentStep, async (step) => {
  showMobileInfo.value = false;
  isDrawerVisible.value = false;
  scrollToPageTop();
  await nextTick();
  scrollToPageTop();
  requestAnimationFrame(scrollToPageTop);
  setTimeout(scrollToPageTop, 50);
  setTimeout(scrollToPageTop, 150);

  const el = step === 0 ? introStageRef.value : (step === 1 ? whyMattersPageRef.value : unifiedPageRef.value);
  if (el) {
    attachScrollObserver(el);
    checkScrollBottom(el);
    setTimeout(() => {
      if (el) checkScrollBottom(el);
    }, 120);
  }
});

const form = reactive({
  name: "",
  company_name: "",
  organization_id: "",
  invitation_token: "",
  t: "",
  email: "",
  contact_number: "",
  consent_given: false,
  // Section One: About You
  function: "",
  function_other: "",
  role: "",
  country: "",
  state_ut: "",
  // Section Two: Inclusion & Identity
  gender: "",
  gender_other: "",
  is_pwd: "",
  is_neurodivergent: "",
  is_marginalized: "",
  // Legacy / DB compatibility
  designation: "",
  has_physical_workspace: "",
  has_suppliers: "",
  suggestions: "",
  // Section Dimension Comments (P7-02)
  note_lc: "",
  note_ro: "",
  note_we: "",
  note_be: "",
  note_tm: "",
  note_ca: "",
  note_pc: "",
  note_sp: "",
  ...Object.fromEntries(DEFAULT_SECTIONS.flatMap(s => s.questions.map(q => [q.field, ""])))
});

const countryOptions = COUNTRIES;
const indianStates = INDIAN_STATES;
const indianUTs = INDIAN_UTS;

const functionOptions = [
  "Administration",
  "Engineering",
  "ESG / Sustainability",
  "Finance",
  "HR / People",
  "Legal & Compliance",
  "Manufacturing / Production",
  "Marketing & Communications",
  "Operations",
  "Project Management",
  "Quality Assurance / Quality Control",
  "Research & Development (R&D)",
  "Sales & Business Development",
  "Supply Chain / Procurement / Logistics",
  "Technology / IT / Product Management",
  "Other"
];

const roleOptions = [
  "Individual Contributor / Team Member",
  "People Manager / Team Lead / Supervisor",
  "Head of Function/Director",
  "Executive / Senior Leadership (C-Suite, Business Unit Head, VP)"
];

const genderOptions = [
  "Woman",
  "Man",
  "Non-binary",
  "Other gender identity",
  "Prefer not to say"
];

const pwdOptions = [
  "Yes",
  "No",
  "Prefer not to say"
];

const neurodivergentOptions = [
  "Yes",
  "No",
  "Don't know / Not sure",
  "Prefer not to say"
];

const marginalizedOptions = [
  "Yes",
  "No",
  "Prefer not to say"
];

function onCountryChange(val) {
  if (val !== "India" && form.state_ut) {
    form.state_ut = "";
    if (errors.state_ut) delete errors.state_ut;
  }
}

watch(() => form.country, (newVal, oldVal) => {
  if (oldVal === "India" && newVal !== "India") {
    form.state_ut = "";
    if (errors.state_ut) delete errors.state_ut;
  }
});

watch(() => form.function, (newVal) => {
  if (newVal !== "Other") {
    form.function_other = "";
    if (errors.function_other) delete errors.function_other;
  }
});

watch(() => form.gender, (newVal) => {
  if (newVal !== "Other gender identity") {
    form.gender_other = "";
  }
});

watch([() => form.role, () => form.function], () => {
  form.designation = form.role ? `${form.role}${form.function ? ` - ${form.function}` : ''}` : (form.function || '');
});

const allQuestionFields = computed(() => sections.value.flatMap(s => s.questions.map(q => q.field)));

const totalAssessmentQuestions = computed(() => allQuestionFields.value.length || 40);

const answeredQuestionsCount = computed(() => {
  return allQuestionFields.value.filter(field => form[field] && form[field].toString().trim() !== "").length;
});

const remainingQuestionsCount = computed(() => {
  return Math.max(0, totalAssessmentQuestions.value - answeredQuestionsCount.value);
});

const progressPercent = computed(() => {
  if (!totalAssessmentQuestions.value) return 0;
  return Math.min(100, Math.round((answeredQuestionsCount.value / totalAssessmentQuestions.value) * 100));
});

const {
  isSaving,
  saveError,
  saveStatus,
  syncToBackend,
  restoreLocalDraft,
  clearDraft,
  draftId,
  draftRestored,
  isSubmitted
} = useDraftSaving(form, currentStep);

async function handleManualSave() {
  if (!form.email || !form.email.trim()) {
    throw new Error("Please enter your email address on the 'Tell Us About You' page before saving your draft.");
  }
  return await syncToBackend(true);
}

onMounted(async () => {
  setupWelcomeAnimation();

  // Dual Entry & Secure Assessment Link Initialization
  // Supports new opaque secure links (/audit?t=SECURE_TOKEN) and legacy links (?token=, ?invite=, ?org=)
  const secureToken = route.query.t;
  const inviteToken = route.params.token || route.query.token || route.query.invite;
  const activeToken = secureToken || inviteToken;

  if (activeToken) {
    isInvitationMode.value = true;
    invitationLoading.value = true;
    try {
      const valRes = await resolveAssessmentLink(activeToken);
      if (valRes && valRes.valid) {
        invitationDetails.value = valRes;
        form.t = activeToken;
        form.invitation_token = activeToken;
        form.company_name = valRes.organization_name;
        isOrgFromLink.value = true;
      } else {
        invitationError.value = valRes?.error || "This assessment link is invalid or has expired.";
      }
    } catch (err) {
      invitationError.value = "Failed to validate assessment link. Please check your connection.";
    } finally {
      invitationLoading.value = false;
    }
  } else {
    loadingOrgs.value = false;
    
    // Legacy support: Check if org query parameter is present (?org=SKY11)
    const orgFromQuery = route.query.org;
    if (orgFromQuery) {
      const decodedOrg = decodeURIComponent(orgFromQuery).trim();
      isInvitationMode.value = true;
      invitationLoading.value = true;
      try {
        const orgRes = await resolveLegacyOrgLink(decodedOrg);
        if (orgRes && orgRes.valid && orgRes.token) {
          // Immediately wipe ?org= from browser address bar and replace with ?t=SECURE_TOKEN
          window.history.replaceState({}, '', `/audit?t=${orgRes.token}`);
          invitationDetails.value = orgRes;
          form.t = orgRes.token;
          form.invitation_token = orgRes.token;
          form.company_name = orgRes.organization_name;
          isOrgFromLink.value = true;
        } else {
          // Wipe ?org= parameter so org identifier is never exposed in URL bar
          window.history.replaceState({}, '', '/audit');
          form.company_name = decodedOrg;
          isOrgFromLink.value = false;
          isInvitationMode.value = false;
        }
      } catch (err) {
        window.history.replaceState({}, '', '/audit');
        form.company_name = decodedOrg;
        isOrgFromLink.value = false;
        isInvitationMode.value = false;
      } finally {
        invitationLoading.value = false;
      }
    }
  }
  try {
    const res = await fetch("/api/form/sections");
    if (res.ok) {
      const data = await res.json();
      if (Array.isArray(data) && data.length > 0) {
        sections.value = data.map(sec => ({
          id: sec.section_code,
          title: sec.title,
          icon: sec.icon || "◆",
          summary: sec.summary || "",
          why: sec.why_it_matters || "",
          points: [],
          tip: sec.tip || "",
          gatingQuestion: sec.gating_question,
          gatingField: sec.gating_field,
          naAllowed: !!sec.gating_question,
          questions: sec.questions.map(q => ({
            field: q.field_name,
            short: q.short_title,
            text: q.question_text,
            depends_on_field: q.depends_on_field,
            depends_on_value: q.depends_on_value,
            allowNA: q.field_name === 'q37' || q.allow_na
          }))
        }));
        // Initialise dynamic fields
        allQuestionFields.value.forEach(f => {
          if (form[f] === undefined) form[f] = "";
        });
        sections.value.forEach(s => {
          if (s.gatingField && form[s.gatingField] === undefined) {
            form[s.gatingField] = "";
          }
        });
      }
    } else {
      console.warn("Could not fetch sections from API, using default sections");
    }
  } catch (e) {
    console.warn("Error loading sections from API, using default sections", e);
  } finally {
    isLoading.value = false;
    const urlToken = form.t || form.invitation_token;
    const urlCompanyName = form.company_name;
    const urlIsOrgFromLink = isOrgFromLink.value;
    const urlIsInvitationMode = isInvitationMode.value;

    const restored = restoreLocalDraft();
    if (urlToken) {
      form.t = urlToken;
      form.invitation_token = urlToken;
      if (urlCompanyName) form.company_name = urlCompanyName;
      isOrgFromLink.value = urlIsOrgFromLink;
      isInvitationMode.value = urlIsInvitationMode;
    } else if (restored && (form.t || form.invitation_token)) {
      isInvitationMode.value = true;
      isOrgFromLink.value = true;
    }
    nextTick(() => {
      const el = currentStep.value === 1 ? whyMattersPageRef.value : unifiedPageRef.value;
      if (el) {
        attachScrollObserver(el);
        checkScrollBottom(el);
      }
    });
  }
});

watch(() => form, (newForm) => {
  Object.keys(newForm).forEach(k => {
    if (newForm[k] && errors[k]) {
      delete errors[k];
    }
  });
}, { deep: true });

async function handleEmailBlur() {
  const em = (form.email || "").trim();
  if (!em) return;
  const parts = em.split("@");
  if (parts.length === 2) {
    const domain = parts[1].toLowerCase();
    const commonPersonal = [
      "gmail.com", "googlemail.com", "yahoo.com", "yahoo.co.in", "outlook.com",
      "hotmail.com", "live.com", "icloud.com", "me.com", "aol.com",
      "proton.me", "protonmail.com", "zoho.com", "mail.com", "yandex.com", "rediffmail.com"
    ];
    if (commonPersonal.includes(domain)) {
      errors.email = true;
      errors.emailMsg = `Please use your corporate work email. '${domain}' is a personal email provider.`;
      return;
    }
  }
  try {
    const res = await validateCorporateEmail(em);
    if (res && !res.eligible) {
      errors.email = true;
      errors.emailMsg = res.error || "Please use your corporate work email.";
    } else {
      if (errors.emailMsg && errors.emailMsg.includes("corporate")) {
        errors.email = false;
        errors.emailMsg = "";
      }
    }
  } catch (err) {
    // Graceful fallback on network error; server validates authoritatively
  }
}

function validateStep() {
  Object.keys(errors).forEach(k => delete errors[k]);
  if (currentStep.value === 0) {
    // Intro screen — no validation needed
  } else if (currentStep.value === 1) {
    // Why This Matters — no validation needed
  } else if (currentStep.value === 2) {
    // Tell Us About You validation - all fields on one page
    // A. Name is optional, but validate characters if provided (NIWI-014)
    if (form.name && form.name.trim()) {
      const nameRegex = /^[a-zA-Z0-9\u00C0-\u024F\u1E00-\u1EFF\s'\-\.]+$/;
      if (!nameRegex.test(form.name.trim())) {
        errors.name = true;
        errors.nameMsg = "Name contains invalid characters. Special characters such as @ are not allowed.";
      }
    }

    // B. Organization validation (Invitation vs Direct text entry)
    if (isInvitationMode.value) {
      if (!form.company_name || invitationError.value) {
        errors.company_name = true;
        errors.company_nameMsg = invitationError.value || "Valid organization invitation required";
      }
    } else {
      // Method A: Text input validation
      if (!form.company_name || !form.company_name.trim()) {
        errors.company_name = true;
        errors.company_nameMsg = "Please enter your organisation name";
      }
    }

    // C. Email ID (required, format validated, corporate eligibility)
    const em = (form.email || "").trim();
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    if (!em) {
      errors.email = true;
      errors.emailMsg = "Email ID is required solely to receive your personalized feedback";
    } else if (!emailRegex.test(em)) {
      errors.email = true;
      errors.emailMsg = "Please enter a valid email address (e.g. name@company.com)";
    } else {
      const parts = em.split("@");
      if (parts.length === 2) {
        const domain = parts[1].toLowerCase();
        const commonPersonal = [
          "gmail.com", "googlemail.com", "yahoo.com", "yahoo.co.in", "outlook.com",
          "hotmail.com", "live.com", "icloud.com", "me.com", "aol.com",
          "proton.me", "protonmail.com", "zoho.com", "mail.com", "yandex.com", "rediffmail.com"
        ];
        if (commonPersonal.includes(domain)) {
          errors.email = true;
          errors.emailMsg = `Please use your corporate work email. '${domain}' is a personal email provider.`;
        }
      }
    }

    // D. Function
    if (!form.function) {
      errors.function = true;
      errors.functionMsg = "Please select your primary function";
    } else if (form.function === "Other" && !(form.function_other || "").trim()) {
      errors.function_other = true;
      errors.function_otherMsg = "Please specify your function";
    }

    // E. Current Role
    if (!form.role) {
      errors.role = true;
      errors.roleMsg = "Please select your current role";
    }

    // F. Country of Work Location
    if (!form.country) {
      errors.country = true;
      errors.countryMsg = "Please select your country of work location";
    } else if (form.country === "India" && !form.state_ut) {
      errors.state_ut = true;
      errors.state_utMsg = "Please select your State or Union Territory";
    }

    // Section Two: Inclusion & Identity
    // A. Gender Identity
    if (!form.gender) {
      errors.gender = true;
      errors.genderMsg = "Please select your gender identity";
    }

    // B. PwD
    if (!form.is_pwd) {
      errors.is_pwd = true;
      errors.is_pwdMsg = "Please select an answer";
    }

    // C. Neurodivergent
    if (!form.is_neurodivergent) {
      errors.is_neurodivergent = true;
      errors.is_neurodivergentMsg = "Please select an answer";
    }

    // D. Historically Marginalized
    if (!form.is_marginalized) {
      errors.is_marginalized = true;
      errors.is_marginalizedMsg = "Please select an answer";
    }

    // Consent
    if (!form.consent_given) {
      errors.consent_given = true;
    }
  } else if (currentStep.value === 3) {
    // Instructions screen ("Before you begin") — no validation needed
  } else if (currentStep.value === feedbackStepIndex.value) {
    // Suggestions & feedback screen is completely optional — no validation needed
    return true;
  } else {
    const section = currentSection.value;

    // Leading gating question — must be answered before anything else
    if (section && section.gatingQuestion) {
      if (!form[section.gatingField]) {
        errors[section.gatingField] = true;
        return Object.keys(errors).length === 0;
      }
      if (form[section.gatingField] === 'No') {
        return true;
      }
    }

    // Validate active questions (NA is a valid answer)
    if (section && section.questions) {
      section.questions.forEach(q => { 
        if (q.depends_on_field && form[q.depends_on_field] !== q.depends_on_value) return;
        if (!form[q.field]) errors[q.field] = true; 
      });
    }
  }
  return Object.keys(errors).length === 0;
}

function scrollToError() {
  nextTick(() => {
    const firstError = document.querySelector('.field-err, .error-message');
    if (firstError) {
      const block = firstError.closest('.q-block') || firstError.closest('.question-block') || firstError.closest('.demo-q-block') || firstError.closest('.field') || firstError.closest('.confidentiality-card');
      if (block) {
        block.scrollIntoView({ behavior: 'smooth', block: 'center' });
        block.classList.remove('shake-animation');
        void block.offsetWidth; // trigger reflow
        block.classList.add('shake-animation');
      }
    }
  });
}

function nextStep() {
  if (validateStep()) {
    currentStep.value++;
    scrollToPageTop();
  } else {
    scrollToError();
  }
}

function prevStep() {
  if (currentStep.value > 0) {
    currentStep.value--;
    scrollToPageTop();
  }
}

function handleRadioKeydown(event, field, opts) {
  if (!Array.isArray(opts) || opts.length === 0) return;
  const key = event.key;
  if (!["ArrowLeft", "ArrowUp", "ArrowRight", "ArrowDown", "Home", "End"].includes(key)) {
    return;
  }
  event.preventDefault();
  const currentIdx = opts.indexOf(form[field]);
  let nextIdx = 0;
  if (key === "Home") {
    nextIdx = 0;
  } else if (key === "End") {
    nextIdx = opts.length - 1;
  } else if (key === "ArrowLeft" || key === "ArrowUp") {
    nextIdx = currentIdx <= 0 ? opts.length - 1 : currentIdx - 1;
  } else if (key === "ArrowRight" || key === "ArrowDown") {
    nextIdx = currentIdx === -1 || currentIdx >= opts.length - 1 ? 0 : currentIdx + 1;
  }
  form[field] = opts[nextIdx];
  const group = event.currentTarget?.closest('[role="radiogroup"]');
  if (group) {
    nextTick(() => {
      const radios = group.querySelectorAll('[role="radio"]');
      if (radios[nextIdx]) {
        radios[nextIdx].focus();
      }
    });
  }
}

function resetForm() {
  form.name = "";
  form.company_name = "";
  form.organization_id = "";
  form.invitation_token = "";
  form.email = "";
  form.contact_number = "";
  form.function = "";
  form.function_other = "";
  form.role = "";
  form.country = "";
  form.state_ut = "";
  form.gender = "";
  form.gender_other = "";
  form.is_pwd = "";
  form.is_neurodivergent = "";
  form.is_marginalized = "";
  form.designation = "";
  form.consent_given = false;
  form.has_physical_workspace = "";
  form.has_suppliers = "";
  form.suggestions = "";
  ["lc", "ro", "we", "be", "tm", "ca", "pc", "sp"].forEach(id => {
    form[`note_${id}`] = "";
  });
  allQuestionFields.value.forEach(f => {
    form[f] = "";
  });
}

function autoFillTestData() {
  const rand = (arr) => arr[Math.floor(Math.random() * arr.length)];
  const answers = ["Yes", "Partially", "No", "Not Sure"];
  const names = ["Alex Johnson", "Priya Sharma", "Jordan Lee", "Sam Clarke", "Morgan Davis"];
  const companies = ["Acme Corp", "BluePeak Ltd", "Nexgen Solutions", "Vertex Group", "Orbis Technologies"];

  // Fill person details with valid demographic values
  form.name = rand(names);
  if (!isInvitationMode.value && availableOrgs.value.length > 0) {
    const chosen = rand(availableOrgs.value);
    form.organization_id = chosen.id;
    form.company_name = chosen.name;
  } else if (!isInvitationMode.value) {
    form.company_name = rand(companies);
  }
  form.email = "test@orchvate.com";
  form.contact_number = "+44 7700 900000";
  form.function = "HR / People";
  form.function_other = "";
  form.role = "People Manager / Team Lead / Supervisor";
  form.country = "India";
  form.state_ut = "Maharashtra";
  form.gender = "Woman";
  form.gender_other = "";
  form.is_pwd = "No";
  form.is_neurodivergent = "Yes";
  form.is_marginalized = "No";
  form.consent_given = true;
  form.designation = "People Manager / Team Lead / Supervisor - HR / People";

  // Gating questions — randomly Yes or No
  form.has_physical_workspace = rand(["Yes", "No"]);
  form.has_suppliers = rand(["Yes", "No"]);

  // Fill all questions with a random answer
  allQuestionFields.value.forEach(f => {
    form[f] = rand(answers);
  });

  // Q37 randomly gets N/A sometimes
  if (Math.random() > 0.5) form.q37 = "N/A";

  console.log("✅ Test data auto-filled with demographic and assessment answers");
}

function generateIdempotencyKey() {
  if (typeof crypto !== "undefined" && crypto.randomUUID) {
    return crypto.randomUUID();
  }
  return "idemp_" + Math.random().toString(36).substring(2, 15) + "_" + Date.now().toString(36);
}

function startFresh() {
  isSubmitted.value = false;
  resetForm();
  clearDraft();
  idempotencyKey.value = "";
  currentStep.value = 0;
  Object.keys(errors).forEach(k => delete errors[k]);
}

async function submit() {
  if (!validateStep()) {
    scrollToError();
    return;
  }
  if (!idempotencyKey.value) {
    idempotencyKey.value = generateIdempotencyKey();
  }
  submitting.value  = true;
  submitError.value = "";
  try {
    // SCORING NOTES FOR BACKEND:
    // 1. Sections marked as "Not Applicable" (gating question = No) should be excluded from scoring
    //    - Section 4 (Built Environment): if form.has_physical_workspace === "No"
    //    - Section 8 (Suppliers & Procurement): if form.has_suppliers === "No"
    // 2. Section 7 (Products & Customer Experience): if q37 = "N/A", rescale section score from /20 to /16
    //    (since q37 becomes non-applicable, calculate section score based on 4 questions instead of 5)
    
    const res = await submitAudit({ ...form, draft_id: draftId.value, idempotency_key: idempotencyKey.value });
    submittedSnapshot.company_name = form.company_name || "";
    submittedSnapshot.email = form.email || "";
    isSubmitted.value = true;
    clearDraft();
    resetForm();
    idempotencyKey.value = "";
    submitted.value = true;
    if (res && res.submission_id) {
      pollSubmissionStatus(res.submission_id);
    }
    window.scrollTo({ top: 0, behavior: "smooth" });
  } catch (e) {
    // Retain idempotencyKey across failed attempts so retry sends identical key
    submitError.value = e.message;
  } finally {
    submitting.value = false;
  }
}

async function pollSubmissionStatus(subId) {
  let attempts = 0;
  while (attempts < 20 && asyncStatus.value !== "COMPLETED" && asyncStatus.value !== "DEAD_LETTERED" && asyncStatus.value !== "FAILED") {
    await new Promise(r => setTimeout(r, 2000));
    try {
      const data = await getSubmissionStatus(subId);
      if (data && data.status) {
        asyncStatus.value = data.status;
        if (data.status === "COMPLETED") break;
      }
    } catch (e) {
      // Ignore polling errors
    }
    attempts++;
  }
}
</script>

<style scoped>
.form-page {
  flex: 1;
  width: 100%;
  height: 100%;
  max-height: 100%;
  min-height: 0;
  overflow: hidden;
  background: transparent;
  display: flex; flex-direction: column;
}

.loader-spinner {
  border: 4px solid var(--c-border);
  border-top: 4px solid var(--c-accent);
  border-radius: 50%;
  width: 40px;
  height: 40px;
  animation: spin 1s linear infinite;
  margin: 0 auto 1rem;
}
@keyframes spin {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}

.form-inner {
  display: flex; flex-direction: column;
  flex: 1; width: 100%;
  height: 100%;
  max-height: 100%;
  min-height: 0;
  overflow: hidden;
}

/* =========================================================
   CINEMATIC WELCOME ENTRANCE ANIMATION (4 PHASES)
   ========================================================= */

.intro-fullpage {
  flex: 1;
  width: 100%;
  height: 100%;
  min-height: 0;
  display: flex;
  flex-direction: column;
  background: var(--bg, #FAFAF8);
  box-sizing: border-box;
  position: relative;
  overflow-y: auto;
  overflow-x: hidden;
  -webkit-overflow-scrolling: touch;
}

.intro-fullpage:not(.anim-ready):not(.anim-done) {
  opacity: 0;
}

/* ── Orchvate Top Branding ── */
.intro-topbar {
  width: 100%;
  padding: 1rem 5% 0;
  display: flex;
  justify-content: flex-end;
  align-items: center;
  box-sizing: border-box;
  flex-shrink: 0;
  z-index: 10;
}

.intro-fullpage.anim-ready:not(.anim-done) .intro-topbar {
  opacity: 0;
  animation: contentGentleFadeUp 0.6s cubic-bezier(0.16, 1, 0.3, 1) 1.8s forwards;
}

.hero-top-branding {
  display: flex;
  justify-content: space-between;
  align-items: center;
  width: 100%;
  margin-bottom: 1rem;
  padding-bottom: 0.75rem;
  border-bottom: 1px solid rgba(22, 16, 87, 0.06);
  gap: 1.5rem;
  flex-shrink: 0;
}

.intro-branding {
  display: inline-flex;
  align-items: center;
  gap: 0.75rem;
  padding: 0.4rem 1.1rem;
  border-radius: 99px;
  background: rgba(255, 255, 255, 0.9);
  backdrop-filter: blur(10px);
  border: 1px solid rgba(22, 16, 87, 0.08);
  box-shadow: 0 2px 12px rgba(22, 16, 87, 0.04);
  transition: transform 0.2s ease, box-shadow 0.2s ease;
  flex-shrink: 0;
}

.intro-branding:hover {
  transform: translateY(-1px);
  box-shadow: 0 4px 16px rgba(22, 16, 87, 0.07);
}

.powered-by-text {
  font-size: 0.72rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.09em;
  color: #64748B;
  font-family: var(--font-body);
}

.intro-orchvate-logo {
  height: 24px;
  width: auto;
  object-fit: contain;
  display: block;
}

/* ── Full-Screen 2-Column Hero ── */
.intro-hero-layout {
  flex: 1;
  width: 100%;
  max-width: 1380px;
  margin: 0 auto;
  padding: 0.85rem 5% 1.25rem;
  display: flex;
  flex-direction: column;
  box-sizing: border-box;
  min-height: 0;
}

.hero-content-wrapper {
  flex: 1;
  display: grid;
  grid-template-columns: 1.12fr 0.88fr;
  grid-template-rows: auto auto;
  gap: 0 3rem;
  align-items: center;
  align-content: center;
  width: 100%;
}

.intro-hero-left {
  grid-column: 1;
  grid-row: 1;
  display: flex;
  flex-direction: column;
  justify-content: center;
  max-width: 640px;
  padding-right: 0;
  width: 100%;
}

.hero-badge-wrap {
  margin-bottom: 0;
  display: flex;
  align-items: center;
  gap: 0.75rem;
}

.niwi-brand-logo {
  height: 40px;
  width: auto;
  border-radius: 8px;
  display: block;
  object-fit: contain;
  box-shadow: 0 2px 8px rgba(22, 16, 87, 0.12);
  user-select: none;
}

.intro-fullpage.anim-ready:not(.anim-done) .anim-hero-niwi {
  opacity: 0;
  animation: headlineGentleFadeUp 0.75s cubic-bezier(0.16, 1, 0.3, 1) 1.4s forwards;
}

.welcome-pill {
  display: inline-flex;
  align-items: center;
  background: transparent;
  color: var(--c-accent, #04907C);
  border: 1.5px solid var(--c-accent, #04907C);
  border-radius: 99px;
  padding: 0.32rem 0.95rem;
  font-size: 0.75rem;
  font-weight: 800;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  font-family: var(--font-body);
  box-sizing: border-box;
  will-change: transform, opacity;
}

/* Phase 1 (0–1s) & Phase 2 (1–1.7s) Welcome Pill */
.intro-fullpage.anim-ready:not(.anim-done) .welcome-pill {
  animation: welcomeCinematicSequence 1.7s cubic-bezier(0.65, 0, 0.35, 1) forwards;
}

@keyframes welcomeCinematicSequence {
  0% {
    opacity: 0;
    transform: translate(var(--start-x, 0px), var(--start-y, 0px)) scale(0.95);
  }
  24% {
    opacity: 1;
    transform: translate(var(--start-x, 0px), var(--start-y, 0px)) scale(1);
  }
  58% {
    opacity: 1;
    transform: translate(var(--start-x, 0px), var(--start-y, 0px)) scale(1);
  }
  100% {
    opacity: 1;
    transform: translate(0, 0) scale(1);
  }
}

.hero-title {
  font-size: clamp(1.65rem, 2.25vw, 2.25rem);
  font-weight: 800;
  color: var(--c-primary-dark, #161057);
  letter-spacing: -0.025em;
  line-height: 1.15;
  margin: 0 0 0.75rem 0;
  max-width: 580px;
  font-family: 'Fraunces', serif;
  cursor: pointer;
  text-wrap: balance;
}

/* Phase 3: Main Headline Appears (1.4–2.2s) */
.intro-fullpage.anim-ready:not(.anim-done) .anim-hero-headline {
  opacity: 0;
  animation: headlineGentleFadeUp 0.75s cubic-bezier(0.16, 1, 0.3, 1) 1.4s forwards;
}

@keyframes headlineGentleFadeUp {
  0% {
    opacity: 0;
    transform: translateY(24px);
  }
  100% {
    opacity: 1;
    transform: translateY(0);
  }
}

.hero-desc {
  font-size: 0.925rem;
  line-height: 1.54;
  color: #374151;
  margin: 0 0 0.55rem 0;
  font-family: var(--font-body);
}

.hero-source-citation {
  font-size: 0.775rem;
  color: #64748B;
  margin: -0.25rem 0 0.6rem 0;
  line-height: 1.4;
  font-style: normal;
}

.hero-desc:last-of-type {
  margin-bottom: 0;
}

.hero-highlight-box {
  background: rgba(241, 245, 249, 0.85);
  border: 1px solid rgba(148, 163, 184, 0.25);
  border-left: 3.5px solid var(--c-primary-dark, #161057);
  border-radius: 10px;
  padding: 0.7rem 1rem;
  margin: 0.6rem 0 0 0;
}

.hero-desc-boxed {
  font-size: 0.875rem;
  line-height: 1.52;
  color: #1e293b;
  margin: 0;
  font-family: var(--font-body);
}

.hero-info-badges {
  display: flex;
  gap: 0.65rem;
  margin: 0.85rem 0 0.4rem 0;
  flex-wrap: wrap;
}

.info-badge {
  display: flex;
  align-items: center;
  gap: 0.45rem;
  padding: 0.45rem 0.85rem;
  border-radius: 8px;
  font-size: 0.84rem;
  font-family: var(--font-body);
  font-weight: 500;
}

.badge-time {
  background: rgba(251, 191, 36, 0.12);
  border: 1px solid rgba(251, 191, 36, 0.3);
  color: #92400e;
}

.badge-perspective {
  background: rgba(139, 92, 246, 0.12);
  border: 1px solid rgba(139, 92, 246, 0.3);
  color: #5b21b6;
}

.badge-icon {
  font-size: 1.1rem;
  line-height: 1;
}

.badge-text {
  line-height: 1.3;
}

.hero-note {
  font-size: 0.84rem;
  line-height: 1.45;
  color: #6b7280;
  margin: 0.25rem 0 0 0;
  font-family: var(--font-body);
  font-style: italic;
}

/* ── Why This Matters Card (Step 1 - Next Page) ── */
.step-why-card {
  background: rgba(4, 144, 124, 0.05);
  border: 1px solid rgba(4, 144, 124, 0.18);
  border-left: 4px solid var(--c-accent, #04907C);
  border-radius: 12px;
  padding: 1.1rem 1.4rem;
  margin-bottom: 1.75rem;
  box-sizing: border-box;
}

.step-why-header {
  margin-bottom: 0.35rem;
}

.step-why-badge {
  font-family: 'Fraunces', serif;
  font-weight: 700;
  font-size: 1.1rem;
  color: var(--c-accent, #04907C);
  letter-spacing: -0.01em;
}

.step-why-text {
  font-size: 0.95rem;
  line-height: 1.62;
  color: #374151;
  margin: 0;
  font-family: var(--font-body);
}

.hero-btn-row {
  grid-column: 1;
  grid-row: 2;
  display: flex;
  justify-content: flex-start;
  margin-top: 0.9rem;
  padding-top: 0;
  width: 100%;
  align-self: start;
}

.hero-cta-btn {
  background: var(--c-primary-dark, #161057);
  color: #ffffff;
  border: none;
  border-radius: 99px;
  padding: 0.65rem 2rem;
  min-height: 46px;
  min-width: 140px;
  font-size: 0.95rem;
  font-weight: 700;
  letter-spacing: 0.01em;
  cursor: pointer;
  transition: background-color 0.2s cubic-bezier(0.4, 0, 0.2, 1),
              transform 0.15s cubic-bezier(0.4, 0, 0.2, 1),
              box-shadow 0.2s cubic-bezier(0.4, 0, 0.2, 1);
  font-family: var(--font-body);
  box-shadow: 0 4px 14px rgba(22, 16, 87, 0.24);
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
  text-align: center;
  line-height: 1;
  outline: none;
}

.hero-cta-btn:hover:not(:disabled) {
  background: #0f0a42;
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(22, 16, 87, 0.35);
}

.hero-cta-btn:active:not(:disabled) {
  transform: scale(0.98);
  box-shadow: 0 2px 8px rgba(22, 16, 87, 0.2);
}

.hero-cta-btn:focus-visible {
  outline: 2.5px solid var(--c-accent, #04907C);
  outline-offset: 3px;
}

.hero-cta-btn:disabled {
  opacity: 0.5;
  cursor: not-allowed;
  transform: none;
  box-shadow: none;
}

/* ── Right Column: Clipart Video Illustration ── */
.intro-hero-right {
  grid-column: 2;
  grid-row: 1 / span 2;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  align-self: center;
  position: relative;
  padding: 0;
  height: auto;
  gap: 1rem;
  margin-top: 0;
}

.clipart-card {
  width: 100%;
  max-width: 540px;
  display: flex;
  justify-content: center;
  align-items: center;
  position: relative;
}

.perspectives-box {
  width: 100%;
  max-width: 540px;
  background: #FFFFFF;
  border: 1px solid rgba(148, 163, 184, 0.25);
  border-radius: 12px;
  padding: 1.1rem 1.75rem;
  text-align: center;
  box-shadow: 0 2px 10px rgba(22, 16, 87, 0.04);
  margin-top: 0;
}

.perspectives-label {
  font-size: 0.75rem;
  font-weight: 700;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--c-accent, #04907C);
  margin-bottom: 0.5rem;
  font-family: var(--font-body);
}

.perspectives-flow {
  font-size: 1.25rem;
  font-weight: 700;
  color: var(--c-primary-dark, #161057);
  font-family: 'Fraunces', serif;
  letter-spacing: -0.01em;
  line-height: 1.3;
}

.hero-clipart-video {
  width: 100%;
  height: auto;
  min-height: 400px;
  max-height: 580px;
  object-fit: contain;
  filter: drop-shadow(0 16px 36px rgba(22, 16, 87, 0.08));
  display: block;
  border: none;
  outline: none;
  background: transparent;
  user-select: none;
  border-radius: 16px;
  transition: transform 0.4s cubic-bezier(0.16, 1, 0.3, 1);
  visibility: visible;
  opacity: 1;
}

.hero-clipart-video:hover {
  transform: translateY(-3px) scale(1.01);
}

.hero-clipart-img {
  width: 100%;
  height: auto;
  max-height: 580px;
  object-fit: contain;
  filter: drop-shadow(0 16px 36px rgba(22, 16, 87, 0.08));
  display: block;
  border-radius: 16px;
}

.niwi-hero-image {
  width: 100%;
  height: auto;
  max-height: clamp(260px, 38vh, 410px);
  object-fit: contain;
  filter: drop-shadow(0 12px 32px rgba(22, 16, 87, 0.08));
  display: block;
  border: none;
  outline: none;
  background: transparent;
  user-select: none;
  border-radius: 12px;
  transition: transform 0.4s cubic-bezier(0.16, 1, 0.3, 1);
}

.niwi-hero-image:hover {
  transform: translateY(-2px) scale(1.01);
}

/* Phase 4: Staggered Content Reveal (1.8s–2.8s) */
.intro-fullpage.anim-ready:not(.anim-done) .anim-hero-visual {
  opacity: 0;
  animation: visualGentleFadeIn 0.85s cubic-bezier(0.16, 1, 0.3, 1) 1.8s forwards;
}

@keyframes visualGentleFadeIn {
  0% {
    opacity: 0;
    transform: translateY(24px) scale(0.96);
  }
  100% {
    opacity: 1;
    transform: translateY(0) scale(1);
  }
}

.intro-fullpage.anim-ready:not(.anim-done) .anim-hero-p1 {
  opacity: 0;
  animation: contentGentleFadeUp 0.6s cubic-bezier(0.16, 1, 0.3, 1) 1.9s forwards;
}

.intro-fullpage.anim-ready:not(.anim-done) .anim-hero-p2 {
  opacity: 0;
  animation: contentGentleFadeUp 0.6s cubic-bezier(0.16, 1, 0.3, 1) 2.1s forwards;
}

.intro-fullpage.anim-ready:not(.anim-done) .anim-hero-p3 {
  opacity: 0;
  animation: contentGentleFadeUp 0.6s cubic-bezier(0.16, 1, 0.3, 1) 2.3s forwards;
}

.intro-fullpage.anim-ready:not(.anim-done) .anim-hero-p4 {
  opacity: 0;
  animation: contentGentleFadeUp 0.6s cubic-bezier(0.16, 1, 0.3, 1) 2.45s forwards;
}

.intro-fullpage.anim-ready:not(.anim-done) .anim-hero-p5 {
  opacity: 0;
  animation: contentGentleFadeUp 0.6s cubic-bezier(0.16, 1, 0.3, 1) 2.6s forwards;
}

.intro-fullpage.anim-ready:not(.anim-done) .anim-hero-cta {
  opacity: 0;
  animation: contentGentleFadeUp 0.6s cubic-bezier(0.16, 1, 0.3, 1) 2.75s forwards;
}

@keyframes contentGentleFadeUp {
  0% {
    opacity: 0;
    transform: translateY(18px);
  }
  100% {
    opacity: 1;
    transform: translateY(0);
  }
}

/* Settled Final State (Phase done & Accessibility) */
.intro-fullpage.anim-done .welcome-pill,
.intro-fullpage.anim-done .anim-hero-niwi,
.intro-fullpage.anim-done .anim-hero-headline,
.intro-fullpage.anim-done .anim-hero-p1,
.intro-fullpage.anim-done .anim-hero-p2,
.intro-fullpage.anim-done .anim-hero-p3,
.intro-fullpage.anim-done .anim-hero-p4,
.intro-fullpage.anim-done .anim-hero-p5,
.intro-fullpage.anim-done .anim-hero-cta,
.intro-fullpage.anim-done .anim-hero-visual,
.intro-fullpage.anim-done .intro-topbar,
.intro-fullpage.anim-done .hero-clipart-video {
  opacity: 1 !important;
  transform: none !important;
  animation: none !important;
  visibility: visible !important;
}

@media (prefers-reduced-motion: reduce) {
  .intro-fullpage,
  .welcome-pill,
  .anim-hero-niwi,
  .anim-hero-headline,
  .anim-hero-p1,
  .anim-hero-p2,
  .anim-hero-p3,
  .anim-hero-p4,
  .anim-hero-p5,
  .anim-hero-cta,
  .anim-hero-visual,
  .intro-topbar,
  .hero-clipart-video {
    opacity: 1 !important;
    transform: none !important;
    animation: none !important;
    transition: none !important;
    visibility: visible !important;
  }
}

/* Responsive adjustments */
@media (max-width: 1200px) {
  .hero-content-wrapper {
    gap: 2rem;
  }
  .hero-title {
    max-width: 100%;
  }
  .clipart-card {
    max-width: 520px;
  }
}

@media (max-width: 1080px) {
  .intro-topbar {
    padding: 1rem 4% 0;
  }
  .intro-hero-layout {
    padding: 1.5rem 4% 3rem;
  }
  .hero-content-wrapper {
    display: flex;
    flex-direction: column;
    gap: 2.5rem;
    align-items: stretch;
  }
  .intro-hero-left {
    order: 1;
    max-width: 100%;
    padding-right: 0;
  }
  .intro-hero-right {
    order: 2;
    padding: 0;
    justify-content: center;
    gap: 1.5rem;
    margin-top: 0;
  }
  .clipart-card {
    max-width: 480px;
    margin: 0 auto;
  }
  .perspectives-box {
    max-width: 480px;
  }
  .niwi-hero-image {
    max-height: 420px;
  }
  .hero-btn-row {
    order: 3;
    display: flex;
    justify-content: flex-start;
    margin-top: 1rem;
    width: 100%;
  }
}

@media (max-width: 640px) {
  .intro-topbar {
    padding: 1rem 5% 0;
    justify-content: flex-end;
  }
  .intro-hero-layout {
    padding: 1.25rem 5% max(3.5rem, calc(env(safe-area-inset-bottom, 24px) + 2rem));
  }
  .hero-top-branding {
    flex-direction: column;
    align-items: flex-start;
    margin-bottom: 1.5rem;
    gap: 0.75rem;
  }
  .hero-content-wrapper {
    display: flex;
    flex-direction: column;
    gap: 1.75rem;
    align-items: stretch;
  }
  .hero-badge-wrap {
    margin-bottom: 0;
  }
  .niwi-brand-logo {
    height: 36px;
  }
  .welcome-pill {
    font-size: 0.7rem;
    padding: 0.3rem 0.85rem;
  }
  .intro-branding {
    align-self: flex-start;
  }
  .hero-title {
    font-size: 1.75rem;
    margin: 1rem 0 1.25rem 0;
  }
  .hero-desc {
    font-size: 0.95rem;
    margin-bottom: 0.875rem;
  }
  .hero-info-badges {
    gap: 0.625rem;
    margin-top: 1.5rem;
  }
  .info-badge {
    font-size: 0.85rem;
    padding: 0.5rem 0.875rem;
  }
  .hero-note {
    font-size: 0.875rem;
  }
  .intro-hero-left {
    order: 1;
    max-width: 100%;
  }
  .intro-hero-right {
    order: 2;
    gap: 1.25rem;
    margin-top: 0;
  }
  .hero-btn-row {
    order: 3;
    margin-top: 1.25rem;
    margin-bottom: 2rem;
    display: flex;
    justify-content: center;
    width: 100%;
  }
  .hero-cta-btn {
    width: 100%;
    max-width: 340px;
    min-height: 46px;
    padding: 0.65rem 1.75rem;
    font-size: 0.95rem;
    justify-content: center;
  }
  .clipart-card {
    max-width: 100%;
  }
  .perspectives-box {
    max-width: 100%;
    padding: 1.25rem 1.5rem;
  }
  .perspectives-label {
    font-size: 0.7rem;
  }
  .perspectives-flow {
    font-size: 1.1rem;
  }
  .niwi-hero-image {
    max-height: 320px;
  }
}

/* =========================================================
   WHY THIS MATTERS PAGE - COMPACT LAYOUT
   ========================================================= */

.why-matters-page {
  width: 100%;
  flex: 1;
  height: 100%;
  max-height: 100%;
  min-height: 0;
  display: flex;
  flex-direction: column;
  background: var(--bg, #FAFAF8);
  overflow: hidden !important;
}

/* ── Compact Header with Logo, Progress, and Orchvate ── */
.why-matters-header {
  position: relative;
  z-index: 50;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0.85rem 2.5rem;
  border-bottom: 1px solid rgba(22, 16, 87, 0.08);
  flex-shrink: 0;
  background: #FFFFFF;
  box-shadow: 0 1px 4px rgba(22, 16, 87, 0.04);
}

/* ── Assessment Top Progress Bar & Indicator ── */
.assessment-progress-wrapper {
  position: relative;
  z-index: 45;
  background: #FFFFFF;
  border-bottom: 1px solid rgba(22, 16, 87, 0.08);
  flex-shrink: 0;
}

.assessment-progress-track {
  width: 100%;
  height: 4px;
  background: rgba(22, 16, 87, 0.08);
  overflow: hidden;
}

.assessment-progress-fill {
  height: 100%;
  background: linear-gradient(90deg, #009070 0%, #10B981 70%, #C8F31D 100%);
  transition: width 0.35s cubic-bezier(0.4, 0, 0.2, 1);
}

.assessment-progress-meta {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0.45rem 2.5rem;
  background: #FCFBF9;
  font-size: 0.8125rem;
  color: #555;
}

.assessment-progress-left {
  display: flex;
  align-items: center;
  gap: 0.75rem;
}

.assessment-progress-step-tag {
  background: rgba(22, 16, 87, 0.07);
  color: #120050;
  font-weight: 600;
  padding: 0.15rem 0.55rem;
  border-radius: 99px;
  font-size: 0.75rem;
  letter-spacing: 0.02em;
}

.assessment-progress-text {
  color: #4B5563;
  font-size: 0.8125rem;
}

.assessment-progress-text strong {
  color: #120050;
  font-weight: 700;
}

.remaining-tag {
  color: #6B7280;
  margin-left: 0.25rem;
}

.remaining-tag.completed {
  color: #009070;
  font-weight: 600;
}

.assessment-progress-badge {
  background: #E6F5F1;
  color: #009070;
  font-weight: 700;
  padding: 0.2rem 0.65rem;
  border-radius: 99px;
  font-size: 0.75rem;
  border: 1px solid rgba(0, 144, 112, 0.2);
}

/* ── Header Save Indicator (Before Orchvate logo) ── */
.header-save-indicator {
  display: inline-flex;
  align-items: center;
  gap: 0.35rem;
  font-size: 0.8125rem;
  font-weight: 500;
  color: #009070;
  padding: 0.2rem 0.6rem;
  border-radius: 99px;
  background: rgba(0, 144, 112, 0.08);
  border: 1px solid rgba(0, 144, 112, 0.18);
  transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1);
  user-select: none;
}

.header-save-indicator.saving {
  color: #120050;
  background: rgba(18, 0, 80, 0.06);
  border-color: rgba(18, 0, 80, 0.15);
}

.header-save-indicator.error {
  color: #DC2626;
  background: #FEF2F2;
  border-color: rgba(220, 38, 38, 0.2);
}

.save-spinner-icon {
  width: 12px;
  height: 12px;
  border: 2px solid rgba(18, 0, 80, 0.2);
  border-top-color: #120050;
  border-radius: 50%;
  animation: save-spin 0.6s linear infinite;
  display: inline-block;
  flex-shrink: 0;
}

@keyframes save-spin {
  to { transform: rotate(360deg); }
}

.save-cloud-icon {
  color: #009070;
  flex-shrink: 0;
}

.save-cloud-icon.idle {
  color: #059669;
  opacity: 0.85;
}

.save-status-text {
  font-size: 0.775rem;
  font-weight: 600;
  letter-spacing: 0.01em;
  line-height: 1;
}

.save-status-text.error {
  color: #DC2626;
}

.save-status-text.idle {
  color: #059669;
}

.header-save-divider {
  width: 1px;
  height: 16px;
  background: rgba(22, 16, 87, 0.14);
  margin: 0 0.15rem;
}

.consent-privacy-link {
  color: #009070;
  text-decoration: underline;
  font-weight: 600;
  transition: color 0.2s ease;
}

.consent-privacy-link:hover {
  color: #120050;
}

@media (max-width: 768px) {
  .assessment-progress-meta {
    padding: 0.45rem 1rem;
    font-size: 0.75rem;
  }
  .assessment-progress-step-tag {
    display: none;
  }
}

.why-header-left {
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.why-niwi-logo {
  height: 32px;
  width: auto;
  border-radius: 6px;
}

.why-niwi-text {
  font-size: 0.7rem;
  font-weight: 600;
  color: var(--c-primary-dark, #161057);
  line-height: 1.2;
  font-family: var(--font-body);
}

.why-header-right {
  display: flex;
  align-items: center;
  gap: 0.65rem;
}

.powered-by-label {
  font-size: 0.6rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: #9CA3AF;
  font-family: var(--font-body);
}

.orchvate-logo-compact {
  height: 20px;
  width: auto;
}

/* ── Three Horizontal Sections Layout (Scrollable Body) ── */
.why-matters-content {
  flex: 1;
  display: flex;
  flex-direction: column;
  padding: 1.15rem 2.5rem 1.75rem;
  max-width: 1240px;
  margin: 0 auto;
  width: 100%;
  overflow-y: auto;
  overflow-x: hidden;
  scroll-behavior: smooth;
  -webkit-overflow-scrolling: touch;
  min-height: 0;
  gap: 1rem;
  box-sizing: border-box;
}

.why-section-box {
  background: #FFFFFF;
  border: 1px solid rgba(22, 16, 87, 0.08);
  border-radius: 16px;
  padding: 1.25rem 1.65rem;
  text-align: left;
  width: 100%;
  box-shadow: 0 2px 10px rgba(22, 16, 87, 0.03);
}

/* Section Card Header Matching Page 1 Typography & Vibe */
.section-card-header {
  display: flex;
  align-items: center;
  gap: 0.65rem;
  margin-bottom: 0.625rem;
}

.section-idx-badge {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  font-family: 'Fraunces', serif;
  font-weight: 700;
  font-size: 0.775rem;
  color: var(--c-accent, #04907C);
  background: rgba(4, 144, 124, 0.08);
  border: 1px solid rgba(4, 144, 124, 0.22);
  border-radius: 6px;
  padding: 0.18rem 0.45rem;
  letter-spacing: 0.03em;
  line-height: 1;
}

.section-card-title {
  font-family: 'Fraunces', serif;
  font-size: 1.15rem;
  font-weight: 700;
  color: var(--c-primary-dark, #161057);
  letter-spacing: -0.015em;
  line-height: 1.25;
  margin: 0;
}

/* ── Section 1: Why This Matters ── */
.section-1 {
  background: #FFFFFF;
}

.section-1-paragraphs {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 2rem;
}

.section-text {
  font-size: 0.95rem;
  line-height: 1.65;
  color: #334155;
  margin: 0;
  font-family: var(--font-body);
}

.section-text strong {
  color: var(--c-primary-dark, #161057);
  font-weight: 600;
}

/* ── Section 2: What NIWI Helps You Do (Process Flow UI) ── */
.section-2 {
  background: #FFFFFF;
  border: 1px solid rgba(22, 16, 87, 0.08);
  border-radius: 16px;
  padding: 1.25rem 1.65rem;
}

.flow-header-area {
  margin-bottom: 0.95rem;
  text-align: left;
}

.flow-badge-wrapper {
  margin-bottom: 0.45rem;
}

.flow-category-tag {
  display: inline-block;
  font-size: 0.75rem;
  font-weight: 700;
  padding: 0.25rem 0.75rem;
  border-radius: 99px;
  letter-spacing: 0.05em;
  text-transform: uppercase;
  font-family: var(--font-body);
}

.flow-category-tag.tag-purple {
  background: #EDE9FE;
  color: #6D28D9;
}

.flow-category-tag.tag-teal {
  background: #CCFBF1;
  color: #0F766E;
}

.flow-category-tag.tag-amber {
  background: #FEF3C7;
  color: #B45309;
}

.flow-main-heading {
  font-family: 'Fraunces', serif;
  font-size: 1.35rem;
  font-weight: 800;
  color: var(--c-primary-dark, #161057);
  letter-spacing: -0.02em;
  line-height: 1.25;
  margin: 0 0 0.35rem 0;
}

.flow-subtitle {
  font-size: 0.92rem;
  line-height: 1.5;
  color: #475569;
  margin: 0;
  font-family: var(--font-body);
}

.process-flow-container {
  display: flex;
  align-items: stretch;
  width: 100%;
  gap: 0;
}

.process-flow-card {
  flex: 1 1 0;
  min-width: 0;
  border-radius: 16px;
  padding: 1.15rem 1.2rem 1.1rem;
  text-align: left;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  box-shadow: 0 2px 6px rgba(22, 16, 87, 0.03);
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.process-flow-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 5px 12px rgba(22, 16, 87, 0.07);
}

.card-purple {
  background: #FAF8FF;
  border: 1.5px solid #C4B5FD;
}

.card-teal {
  background: #F0FDFA;
  border: 1.5px solid #5EEAD4;
}

.card-amber {
  background: #FFFDF5;
  border: 1.5px solid #FDE68A;
}

.flow-card-top {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  margin-bottom: 0.75rem;
}

.flow-circle-badge {
  width: 38px;
  height: 38px;
  border-radius: 50%;
  background: #FFFFFF;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  font-family: 'Fraunces', serif;
  font-weight: 700;
  font-size: 0.95rem;
  flex-shrink: 0;
}

.badge-purple {
  border: 1.5px solid #8B5CF6;
  color: #7C3AED;
}

.badge-teal {
  border: 1.5px solid #0D9488;
  color: #0F766E;
}

.badge-amber {
  border: 1.5px solid #D97706;
  color: #B45309;
}

.flow-card-heading {
  font-family: 'Fraunces', serif;
  font-size: 1.15rem;
  font-weight: 800;
  color: var(--c-primary-dark, #161057);
  line-height: 1.25;
  margin: 0;
  letter-spacing: -0.01em;
}

.flow-card-body {
  font-size: 0.9rem;
  line-height: 1.55;
  color: #334155;
  margin: 0;
  font-family: var(--font-body);
  flex-grow: 1;
}

.flow-card-accent-bar {
  height: 2.5px;
  border-radius: 99px;
  width: 100%;
  margin-top: 1.25rem;
}

.bar-purple {
  background: #A78BFA;
}

.bar-teal {
  background: #2DD4BF;
}

.bar-amber {
  background: #FBBF24;
}

/* Arrow Connectors */
.flow-connector {
  display: flex;
  align-items: center;
  align-self: center;
  flex: 0 0 auto;
  width: 50px;
  padding: 0 2px;
}

.connector-line {
  flex: 1;
  height: 5px;
  background: #7FE3D4;
  border-radius: 3px 0 0 3px;
}

.connector-arrowhead {
  flex-shrink: 0;
  margin-left: -3px;
}

.trailing-connector {
  width: 42px;
}

/* ── Section 3: Why Neuro-Inclusion Matters ── */
.section-3 {
  background: #FFFFFF;
}

.section-desc-lead {
  font-size: 0.95rem;
  line-height: 1.55;
  color: #475569;
  margin: 0.35rem 0 1.25rem 0;
  font-family: var(--font-body);
  text-align: left;
}

.benefits-cards-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 1.15rem;
  align-items: stretch;
}

.benefit-card {
  border-radius: 16px;
  padding: 1.1rem 1.15rem 1.05rem;
  text-align: left;
  display: flex;
  flex-direction: column;
  box-shadow: 0 2px 6px rgba(22, 16, 87, 0.02);
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.benefit-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 5px 12px rgba(22, 16, 87, 0.06);
}

.benefit-mint {
  background: #EBF8F4;
  border: 1px solid #CCFBF1;
}

.benefit-amber {
  background: #FEF9E7;
  border: 1px solid #FEF3C7;
}

.benefit-blue {
  background: #EEF4FF;
  border: 1px solid #DBEAFE;
}

.benefit-icon-badge {
  width: 44px;
  height: 44px;
  border-radius: 12px;
  background: #FFFFFF;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 0.85rem;
  box-shadow: 0 1px 4px rgba(22, 16, 87, 0.05);
  flex-shrink: 0;
}

.benefit-title {
  font-family: 'Fraunces', serif;
  font-size: 1.05rem;
  font-weight: 800;
  color: var(--c-primary-dark, #161057);
  line-height: 1.25;
  margin: 0 0 0.45rem 0;
  letter-spacing: -0.01em;
}

.benefit-text {
  font-size: 0.875rem;
  line-height: 1.55;
  color: #334155;
  margin: 0;
  font-family: var(--font-body);
}

/* ── Info Badges Row (Pill Bar) ── */
.info-badges-pill-bar {
  display: flex;
  align-items: center;
  justify-content: space-around;
  background: #FFFDF5;
  border: 1.5px solid #FEF3C7;
  border-radius: 9999px;
  padding: 0.65rem 1.75rem;
  width: 100%;
  max-width: 820px;
  margin: 0.85rem auto 0;
  box-shadow: 0 1px 3px rgba(217, 119, 6, 0.04);
}

.info-pill-item {
  display: flex;
  align-items: center;
  gap: 0.75rem;
}

.pill-badge-circle {
  width: 32px;
  height: 32px;
  border-radius: 50%;
  background: #FFFFFF;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  font-family: 'Fraunces', serif;
  font-weight: 700;
  font-size: 0.9rem;
  flex-shrink: 0;
}

.circle-amber {
  border: 1.5px solid #F59E0B;
  color: #D97706;
}

.circle-red {
  border: 1.5px solid #EF4444;
  color: #DC2626;
}

.pill-badge-label {
  font-family: 'Fraunces', serif;
  font-weight: 700;
  font-size: 0.95rem;
  color: var(--c-primary-dark, #161057);
}

/* ── Perspective Note (Pill Banner) ── */
.perspective-note-pill {
  display: flex;
  align-items: center;
  gap: 1rem;
  padding: 0.75rem 1.5rem;
  background: #F1F4FD;
  border-radius: 14px;
  text-align: left;
  max-width: 820px;
  width: 100%;
  margin: 0.15rem auto 0;
}

.perspective-eye-icon {
  flex-shrink: 0;
  display: flex;
  align-items: center;
  justify-content: center;
}

.perspective-pill-content {
  flex: 1;
}

.perspective-pill-title {
  font-family: 'Fraunces', serif;
  font-size: 1rem;
  font-weight: 800;
  color: var(--c-primary-dark, #161057);
  margin: 0 0 0.15rem 0;
  letter-spacing: -0.01em;
}

.perspective-pill-desc {
  font-size: 0.875rem;
  line-height: 1.5;
  color: #475569;
  margin: 0;
  font-family: var(--font-body);
}

/* ── Responsive Styles for Step 1 ── */
@media (max-width: 1080px) {
  .why-matters-content {
    padding: 1rem 1.75rem 2rem;
    gap: 1.15rem;
  }
  .benefits-cards-grid {
    grid-template-columns: repeat(2, 1fr);
    gap: 1rem;
  }
  .flow-connector {
    width: 28px;
  }
  .flow-card-heading {
    font-size: 1.05rem;
  }
  .flow-card-body {
    font-size: 0.85rem;
  }
  .info-badges-pill-bar {
    padding: 0.65rem 1.5rem;
  }
  .pill-badge-label {
    font-size: 0.9rem;
  }
}

@media (max-width: 768px) {
  .why-matters-content {
    padding: 1rem 1.25rem 2rem;
  }
  .section-1-paragraphs {
    grid-template-columns: 1fr;
    gap: 0.875rem;
  }
  .process-flow-container {
    flex-direction: column;
    gap: 0.875rem;
  }
  .flow-connector {
    display: none;
  }
  .process-flow-card {
    width: 100%;
  }
  .info-badges-pill-bar {
    flex-direction: column;
    gap: 0.75rem;
    border-radius: 16px;
    align-items: flex-start;
    padding: 0.85rem 1.25rem;
  }
}

@media (max-width: 640px) {
  .why-matters-page {
    height: 100%;
    max-height: 100%;
    flex: 1;
    min-height: 0;
    overflow: hidden !important;
  }
  .why-matters-header {
    padding: 0.75rem 1rem;
  }
  .why-matters-content {
    padding: 1rem 1rem 2rem;
    gap: 1rem;
    overflow-y: auto !important;
    -webkit-overflow-scrolling: touch;
  }
  .benefits-cards-grid {
    grid-template-columns: 1fr;
    gap: 0.75rem;
  }
  .perspective-note-pill {
    padding: 0.85rem 1.15rem;
    max-width: 100%;
  }
}

/* ── Inline Navigation Bar (at end of question content, visible once user scrolls down) ── */
.inline-nav-bar {
  display: flex !important;
  justify-content: space-between !important;
  align-items: center !important;
  gap: 1rem !important;
  padding: 1.1rem 0 0.5rem !important;
  margin-top: 1rem !important;
  border-top: 1.5px solid rgba(22, 16, 87, 0.10) !important;
  width: 100% !important;
  box-sizing: border-box !important;
}

.inline-nav-bar > :first-child {
  flex: 0 0 auto !important;
}

.inline-nav-bar .step-nav-mid {
  display: flex !important;
  justify-content: center !important;
  align-items: center !important;
  gap: 0.75rem !important;
  flex: 1 1 auto !important;
}

.inline-nav-bar .step-nav-mid:empty {
  display: none !important;
}

.inline-nav-bar > :last-child {
  flex: 0 0 auto !important;
}

.scroll-bottom-clearance {
  display: none !important;
  height: 0 !important;
  width: 100% !important;
  flex-shrink: 0 !important;
}

.inline-nav-bar .btn-back-compact,
.btn-back-compact {
  background: #FFFFFF !important;
  border: 1.5px solid rgba(22, 16, 87, 0.22) !important;
  color: var(--c-primary-dark, #161057) !important;
  border-radius: 99px !important;
  padding: 0.65rem 1.6rem !important;
  font-size: 0.925rem !important;
  font-weight: 600 !important;
  cursor: pointer !important;
  white-space: nowrap !important;
  display: inline-flex !important;
  align-items: center !important;
  justify-content: center !important;
  transition: all 0.2s cubic-bezier(0.16, 1, 0.3, 1) !important;
  min-height: 44px !important;
  box-sizing: border-box !important;
}

.inline-nav-bar .btn-back-compact:hover,
.btn-back-compact:hover {
  background: rgba(22, 16, 87, 0.05) !important;
  border-color: var(--c-primary-dark, #161057) !important;
  transform: translateY(-1px) !important;
}

.inline-nav-bar .btn-next-compact,
.btn-next-compact {
  background: #161057 !important;
  color: #FFFFFF !important;
  border: none !important;
  border-radius: 99px !important;
  padding: 0.65rem 1.85rem !important;
  font-size: 0.925rem !important;
  font-weight: 700 !important;
  cursor: pointer !important;
  white-space: nowrap !important;
  display: inline-flex !important;
  align-items: center !important;
  justify-content: center !important;
  box-shadow: 0 4px 14px rgba(22, 16, 87, 0.22) !important;
  transition: all 0.2s cubic-bezier(0.16, 1, 0.3, 1) !important;
  min-height: 44px !important;
  box-sizing: border-box !important;
}

.inline-nav-bar .btn-next-compact:hover,
.btn-next-compact:hover {
  background: #0D0A35 !important;
  transform: translateY(-1px) !important;
  box-shadow: 0 6px 18px rgba(22, 16, 87, 0.32) !important;
}

.inline-nav-bar .btn-submit,
.btn-submit {
  background: linear-gradient(135deg, #04907C 0%, #037A69 100%) !important;
  color: #FFFFFF !important;
  border: none !important;
  border-radius: 99px !important;
  padding: 0.65rem 2rem !important;
  font-weight: 700 !important;
  font-size: 0.95rem !important;
  box-shadow: 0 4px 16px rgba(4, 144, 124, 0.3) !important;
  transition: all 0.2s ease !important;
  cursor: pointer !important;
  white-space: nowrap !important;
  display: inline-flex !important;
  align-items: center !important;
  justify-content: center !important;
  min-height: 44px !important;
  box-sizing: border-box !important;
}

.inline-nav-bar .btn-submit:hover:not(:disabled),
.btn-submit:hover:not(:disabled) {
  transform: translateY(-1px) !important;
  box-shadow: 0 6px 20px rgba(4, 144, 124, 0.4) !important;
}

/* Base button transitions */
.btn-back-compact,
.btn-next-compact,
.btn-submit {
  transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1);
}

.step-nav-mid {
  display: flex;
  gap: 0.75rem;
  justify-content: center;
  align-items: center;
}

.btn-start-fresh {
  background: transparent;
  color: var(--text-muted, #6B7280);
  border: 1.5px solid var(--border, rgba(22, 16, 87, 0.15));
  padding: 0.5rem 1.1rem;
  border: 1.5px solid rgba(22, 16, 87, 0.18);
  padding: 0.55rem 1.15rem;
  border-radius: 99px;
  font-weight: 600;
  font-family: var(--font-body);
  cursor: pointer;
  font-size: 0.85rem;
  font-size: 0.82rem;
  white-space: nowrap;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 0.35rem;
  transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1);
}

.btn-start-fresh:hover {
  background: rgba(22, 16, 87, 0.05);
  color: var(--c-primary-dark, #161057);
}

.btn-back-compact {
  background: transparent;
  border: 1.5px solid var(--border, rgba(22, 16, 87, 0.15));
  border-radius: 99px;
  padding: 0.6rem 1.5rem;
  font-size: 0.875rem;
  font-weight: 600;
  cursor: pointer;
  color: var(--c-primary-dark, #161057);
  font-family: var(--font-body);
}

.btn-back-compact:hover {
  background: rgba(22, 16, 87, 0.05);
  transform: translateY(-1px);
}

.btn-next-compact {
  background: var(--c-primary-dark, #161057);
  color: #FFFFFF;
  border: none;
  border-radius: 99px;
  padding: 0.6rem 1.75rem;
  font-size: 0.875rem;
  padding: 0.65rem 1.6rem;
  font-size: 0.88rem;
  font-weight: 700;
  cursor: pointer;
  font-family: var(--font-body);
  box-shadow: 0 2px 8px rgba(22, 16, 87, 0.2);
  box-shadow: 0 3px 12px rgba(22, 16, 87, 0.22);
  white-space: nowrap;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1);
}

.btn-next-compact:hover {
  background: #0f0a42;
  transform: translateY(-1px);
  box-shadow: 0 4px 12px rgba(22, 16, 87, 0.3);
  box-shadow: 0 6px 18px rgba(22, 16, 87, 0.32);
}

.btn-submit {
  background: var(--c-primary-dark, #161057);
  color: #FFFFFF;
  border: none;
  border-radius: 99px;
  padding: 0.6rem 1.75rem;
  font-size: 0.875rem;
  padding: 0.65rem 1.75rem;
  font-size: 0.88rem;
  font-weight: 700;
  cursor: pointer;
  font-family: var(--font-body);
  box-shadow: 0 2px 8px rgba(22, 16, 87, 0.2);
  box-shadow: 0 3px 12px rgba(22, 16, 87, 0.22);
  white-space: nowrap;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1);
}

.btn-submit:hover:not(:disabled) {
  background: #0f0a42;
  transform: translateY(-1px);
  box-shadow: 0 4px 12px rgba(22, 16, 87, 0.3);
  box-shadow: 0 6px 18px rgba(22, 16, 87, 0.32);
}

.btn-submit:disabled {
  opacity: 0.5;
  cursor: not-allowed;
  box-shadow: none;
}

@media (max-width: 1080px) {
  .why-matters-footer {
    padding: 1rem 2rem;
  }
}


/* Step layout — progress left | form + aside right */
.step-wrap {
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  min-height: 0;
  overflow: hidden;
  padding: 1.25rem 2rem 1.25rem;
  width: 100%;
}

.step-layout {
  display: grid;
  grid-template-columns: 260px minmax(0, 1fr);
  gap: 1.75rem;
  width: 100%;
  max-width: 100%;
  height: 100%;
  min-height: 0;
  margin: 0;
  align-items: stretch;
  transition: grid-template-columns 0.45s cubic-bezier(0.16, 1, 0.3, 1),
              gap 0.45s cubic-bezier(0.16, 1, 0.3, 1);
}
.step-layout--no-sidebar {
  grid-template-columns: minmax(0, 1fr);
  max-width: 100%;
}

.step-center {
  display: grid;
  grid-template-columns: minmax(0, 1fr) 380px;
  gap: 1.75rem;
  min-width: 0;
  min-height: 0;
  height: 100%;
  transition: grid-template-columns 0.45s cubic-bezier(0.4, 0, 0.2, 1),
              gap 0.45s cubic-bezier(0.4, 0, 0.2, 1);
}
.step-center--full {
  grid-template-columns: minmax(0, 1fr) 0px;
  gap: 0;
}

.step-main {
  display: flex;
  flex-direction: column;
  min-width: 0;
  min-height: 0;
  height: 100%;
  overflow: hidden;
}

.step-card {
  flex: 1;
  min-height: 0;
  display: flex;
  flex-direction: column;
  overflow: hidden;
  background: #ffffff;
  border-radius: 24px;
  padding: 0;
  border: 1px solid rgba(22, 16, 87, 0.1);
  box-shadow: 0 4px 24px rgba(22, 16, 87, 0.04);
  width: 100%;
}

.step-card-head {
  flex-shrink: 0;
  padding: 1.5rem 3.5rem 0;
  border-bottom: 1px solid #F0ECE4;
  padding-bottom: 1rem;
  margin-bottom: 1.5rem;
}

.questions-scroll {
  flex: 1;
  min-height: 0;
  overflow: visible;
  padding: 0.75rem 3.5rem 2rem;
}

/* No scrolling for demographics (step 2) - use pagination instead */
.demographics-form .questions-scroll {
  overflow-y: visible;
}

/* Smooth scroll behavior */
html {
  scroll-behavior: smooth;
}

.questions-scroll {
  scroll-behavior: smooth;
}

.questions-scroll::-webkit-scrollbar {
  width: 8px;
}

.questions-scroll::-webkit-scrollbar-track {
  background: rgba(4, 144, 124, 0.08);
  border-radius: 4px;
}

.questions-scroll::-webkit-scrollbar-thumb {
  background: rgba(4, 144, 124, 0.3);
  border-radius: 4px;
  transition: background 0.2s;
}

.questions-scroll::-webkit-scrollbar-thumb:hover {
  background: rgba(4, 144, 124, 0.5);
}

.step-actions {
  flex-shrink: 0;
  padding: 1.25rem 3.5rem 1.5rem;
  margin-top: 0;
  border-top: 1px solid rgba(22, 16, 87, 0.08);
  background: #ffffff;
}

/* Progress — left sidebar */
.progress-sidebar {
  min-height: 0;
  height: 100%;
  overflow-y: auto;
  align-self: stretch;
  -ms-overflow-style: none;
  scrollbar-width: none;
  background: var(--c-white);
  border: 1px solid rgba(28, 26, 24, 0.08);
  border-radius: 16px;
  box-shadow: 0 2px 12px rgba(28, 26, 24, 0.07);
  animation: sideSlide 0.45s cubic-bezier(0.16, 1, 0.3, 1) both;
}
@keyframes sideSlide {
  from { transform: translateX(-20px); opacity: 0; }
  to   { transform: translateX(0);     opacity: 1; }
}
.progress-sidebar::-webkit-scrollbar { display: none; }
.progress-wrap {
  display: flex;
  flex-direction: column;
  padding: 20px 16px 20px;
  min-height: 100%;
}
.progress-header {
  display: flex; flex-direction: column; gap: 4px;
  margin-bottom: 16px; padding-bottom: 16px;
  border-bottom: 1px solid rgba(28, 26, 24, 0.08);
}
.progress-phase {
  font-size: 10px; font-weight: 600; color: var(--ink2, #4a4540);
  text-transform: uppercase; letter-spacing: 0.1em;
  opacity: 0.5;
  line-height: 1.3;
}
.progress-pct {
  font-size: 28px; font-weight: 700; color: var(--c-accent);
  font-family: 'Fraunces', serif;
  line-height: 1;
}
.progress-count {
  font-size: 12px; font-weight: 500; color: #888;
}
/* thin progress bar under header */
.progress-pct-bar {
  height: 4px; background: rgba(4,144,124,0.12);
  border-radius: 99px; overflow: hidden; margin-top: 4px;
}
.progress-pct-fill {
  height: 100%; background: var(--c-accent);
  border-radius: 99px;
  transition: width 0.6s cubic-bezier(0.16, 1, 0.3, 1);
}

.progress-track--vertical {
  --progress-dot: 20px;
  --progress-rail: 1.5px;
  --progress-pad: 6px;
  position: relative;
  flex: 1;
}
.progress-track--vertical .progress-rail {
  position: absolute;
  left: calc(var(--progress-dot) / 2 - var(--progress-rail) / 2);
  top: calc(var(--progress-pad) + var(--progress-dot));
  bottom: calc(var(--progress-pad) + var(--progress-dot));
  width: var(--progress-rail);
  background: rgba(28, 26, 24, 0.1);
  border-radius: 99px;
  overflow: hidden;
  z-index: 0;
  pointer-events: none;
}
.progress-track--vertical .progress-fill {
  width: 100%;
  height: 0;
  min-height: 0;
  background: var(--c-accent);
  border-radius: 99px;
  transition: height 0.5s cubic-bezier(0.16, 1, 0.3, 1);
}
.progress-track--vertical .progress-steps {
  display: flex;
  flex-direction: column;
  gap: 2px;
  position: relative;
  z-index: 1;
  list-style: none;
}
.progress-track--vertical .progress-step {
  display: flex;
  align-items: center;
  gap: 10px;
  background: none;
  border: none;
  cursor: pointer;
  padding: var(--progress-pad) 6px;
  text-align: left;
  width: 100%;
  border-radius: 8px;
  transition: background 0.15s ease;
}
.progress-track--vertical .progress-step:hover:not(:disabled) {
  background: rgba(28, 26, 24, 0.04);
}
.progress-step:disabled { cursor: default; }
.progress-step.done:not(:disabled), .progress-step.active { cursor: pointer; }

/* The number dot */
.progress-track--vertical .progress-step-dot {
  width: var(--progress-dot);
  height: var(--progress-dot);
  border-radius: 50%;
  background: rgba(28, 26, 24, 0.06);
  border: 1.5px solid rgba(28, 26, 24, 0.15);
  display: grid;
  place-items: center;
  font-size: 9px;
  font-weight: 700;
  color: rgba(28, 26, 24, 0.5);
  flex-shrink: 0;
  transition: all 0.22s ease;
  position: relative;
  z-index: 1;
  font-family: 'DM Sans', 'Inter', sans-serif;
  letter-spacing: 0;
}
.progress-step.done .progress-step-dot {
  background: var(--c-accent);
  border-color: var(--c-accent);
  color: #FFFFFF;
}
.progress-step.active .progress-step-dot {
  background: #1c1a18;
  border-color: #1c1a18;
  color: #FFFFFF;
  box-shadow: 0 2px 8px rgba(28, 26, 24, 0.25);
}
.step-check { font-size: 9px; line-height: 1; }
.progress-step-label {
  font-size: 11px; font-weight: 500; color: rgba(28, 26, 24, 0.4);
  line-height: 1.35;
  transition: color 0.15s;
}
.progress-step.active .progress-step-label { color: #1c1a18; font-weight: 600; opacity: 1; }
.progress-step.done  .progress-step-label  { color: var(--c-accent); font-weight: 500; opacity: 1; }

/* Aside panel */
.step-aside {
  min-height: 0;
  height: 100%;
  overflow-y: auto;
  overflow-x: hidden;
  align-self: stretch;
  -ms-overflow-style: none;
  scrollbar-width: none;
  background: transparent;
  border-radius: 20px;
  border: 2px solid var(--c-border);
  box-shadow: 6px 6px 0 rgba(4, 144, 124, 0.18);
  /* Smooth collapse */
  opacity: 1;
  transform: translateX(0);
  transition: opacity 0.4s ease, transform 0.4s ease, border-width 0.4s ease;
}
.step-aside--hidden {
  opacity: 0;
  transform: translateX(24px);
  pointer-events: none;
  border-width: 0;
  box-shadow: none;
}
.step-aside::-webkit-scrollbar { display: none; }
.aside-card {
  padding: 1.25rem 1.5rem 1.5rem;
  color: var(--c-primary-dark);
  min-height: 100%;
  display: flex;
  flex-direction: column;
  animation: asideIn 0.35s ease;
  background: #ffffff;
  border-radius: 18px;
}
@keyframes asideIn {
  from { opacity: 0; transform: translateY(8px); }
  to   { opacity: 1; transform: translateY(0); }
}
.aside-header {
  display: flex;
  justify-content: flex-end;
  align-items: flex-start;
  margin-bottom: 0.5rem;
  flex-shrink: 0;
}
.aside-logo-img {
  height: 44px;
  width: auto;
  max-width: 100%;
  object-fit: contain;
  display: block;
  border-radius: 6px;
}
.aside-tag {
  display: inline-block; font-size: 0.68rem; font-weight: 800;
  text-transform: uppercase; letter-spacing: 0.08em;
  color: var(--c-accent); margin: 0 0 0.35rem;
  font-family: 'Inter', sans-serif;
}
.aside-title {
  font-size: 1.55rem; font-weight: 800; line-height: 1.2;
  margin: 0 0 0.65rem; color: var(--c-primary-dark);
  font-family: 'Inter', sans-serif; letter-spacing: -0.02em;
}
.aside-summary {
  font-size: 0.9rem; line-height: 1.65; color: #555;
  margin: 0 0 1.25rem;
  font-family: 'Inter', sans-serif;
}
.aside-block h3 {
  font-size: 0.7rem; font-weight: 800; text-transform: uppercase;
  letter-spacing: 0.08em; color: var(--c-accent); margin-bottom: 0.4rem;
  font-family: 'Inter', sans-serif;
}
.aside-block p {
  font-size: 0.85rem; line-height: 1.55; color: #444;
  margin-bottom: 1rem;
  font-family: 'Inter', sans-serif;
}
.aside-points {
  list-style: none; margin: 0 0 1.25rem; padding: 0;
  display: flex; flex-direction: column; gap: 0.5rem;
}
.aside-points li {
  font-size: 0.82rem; color: #333;
  padding-left: 1.1rem; position: relative; line-height: 1.45;
  font-family: 'Inter', sans-serif;
}
.aside-points li::before {
  content: ""; position: absolute; left: 0; top: 0.45em;
  width: 6px; height: 6px; border-radius: 50%;
  background: var(--c-accent);
}
.aside-progress-mini {
  padding-top: 1rem; border-top: 1px solid rgba(4, 144, 124, 0.2);
  margin-top: auto;
}
.aside-progress-mini span {
  font-size: 0.75rem; color: #888;
  display: block; margin-bottom: 0.5rem;
  font-family: 'Inter', sans-serif;
}
.mini-bar {
  height: 6px; background: rgba(4, 144, 124, 0.12);
  border-radius: 99px; overflow: hidden;
}
.mini-fill {
  height: 100%; background: var(--c-accent);
  border-radius: 99px; transition: width 0.3s ease;
}

.step-tag { display: inline-flex; align-items: center; background: transparent; color: var(--c-primary-dark); font-size: 0.68rem; font-weight: 800; padding: 0.25rem 0.75rem; border-radius: 99px; text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 0.6rem; border: 1.5px solid rgba(22, 16, 87, 0.3); font-family: var(--font-body); }
.step-head-row { display: flex; align-items: baseline; gap: 1rem; flex-wrap: wrap; }
.h1-green { font-size: 1.5rem; font-weight: 800; color: var(--c-primary-dark); letter-spacing: -0.025em; line-height: 1.2; margin-bottom: 0.5rem; font-family: 'Fraunces', serif; }
.h1-navy { font-size: 1.65rem; font-weight: 800; color: var(--c-primary-dark); letter-spacing: -0.025em; line-height: 1.2; margin-bottom: 0.5rem; font-family: 'Fraunces', serif; cursor: pointer; }
.step-sub { color: #64748B; font-size: 0.8rem; margin-bottom: 0; line-height: 1.45; }
.step-sub-inline { color: #64748B; font-size: 0.8rem; white-space: nowrap; margin-bottom: 0; align-self: flex-end; padding-bottom: 0.35rem; }

/* =========================================================
   DEMOGRAPHICS FORM - CLEAN PROFESSIONAL DESIGN
   ========================================================= */

.demographics-form {
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
  max-width: 100%;
  width: 100%;
  box-sizing: border-box;
  padding-bottom: 4rem;
}

/* Section Cards with numbered headers */
.section-card {
  background: #FFFFFF;
  border: 1px solid #E5E7EB;
  border-radius: 8px;
  padding: 0;
  width: 100%;
  box-sizing: border-box;
  overflow: visible;
}

.section-header {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  padding: 1rem 1.5rem;
  background: linear-gradient(135deg, #E8F5F3 0%, #F0F9F7 100%);
  border-bottom: 1px solid #E5E7EB;
}

.section-number {
  width: 28px;
  height: 28px;
  border-radius: 50%;
  background: #047C69;
  color: #FFFFFF;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 700;
  font-size: 0.875rem;
  flex-shrink: 0;
}

.section-title {
  font-family: 'Fraunces', serif;
  font-weight: 700;
  font-size: 1.05rem;
  color: #1F2937;
  margin: 0;
  letter-spacing: -0.01em;
}

.section-description {
  font-size: 0.8125rem;
  line-height: 1.5;
  color: #6B7280;
  margin: 0 0 1.25rem 0;
  padding: 1.25rem 1.5rem 0 1.5rem;
}

/* Fields Grid - Two columns */
.fields-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 1rem;
  padding: 1.5rem;
  width: 100%;
  min-width: 0;
  box-sizing: border-box;
}

.field-group {
  display: flex;
  flex-direction: column;
  min-width: 0;
  box-sizing: border-box;
}

.field-group.full-width {
  grid-column: 1 / -1;
}

.field-label {
  display: block;
  font-size: 0.8125rem;
  font-weight: 600;
  color: #374151;
  margin-bottom: 0.375rem;
  line-height: 1.4;
  word-wrap: break-word;
  overflow-wrap: break-word;
}

.optional-label {
  font-weight: 400;
  color: #6B7280;
  font-style: italic;
}

.field-label-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 0.375rem;
}

.invite-prefilled-badge {
  display: inline-flex;
  align-items: center;
  gap: 0.35rem;
  font-size: 0.75rem;
  font-weight: 600;
  color: #047C69;
  background: #E6F4F1;
  padding: 0.15rem 0.55rem;
  border-radius: 99px;
  border: 1px solid rgba(4, 124, 105, 0.2);
}

.locked-input-wrapper {
  position: relative;
  display: flex;
  align-items: center;
  width: 100%;
}

.field-input-locked {
  background-color: #F8FAFC !important;
  color: #475569 !important;
  cursor: not-allowed;
  border-color: #E2E8F0 !important;
  font-weight: 500;
  box-shadow: none !important;
}

.field-locked-badge {
  display: none !important;
}

.locked-icon {
  display: none !important;
}

.hero-invite-banner {
  display: inline-flex;
  align-items: center;
  gap: 0.6rem;
  background: rgba(230, 244, 241, 0.95);
  border: 1px solid rgba(4, 124, 105, 0.3);
  padding: 0.5rem 1rem;
  border-radius: 8px;
  margin-bottom: 1rem;
  font-size: 0.875rem;
  color: #0F172A;
  box-shadow: 0 2px 8px rgba(4, 124, 105, 0.08);
}

.invite-banner-tag {
  display: inline-block;
  margin-left: 0.5rem;
  font-size: 0.7rem;
  font-weight: 700;
  color: #047C69;
  background: #FFFFFF;
  padding: 0.1rem 0.45rem;
  border-radius: 4px;
  border: 1px solid rgba(4, 124, 105, 0.25);
}

.hero-invite-error {
  display: flex;
  align-items: center;
  gap: 0.6rem;
  background: #FEF2F2;
  border: 1px solid #FCA5A5;
  color: #991B1B;
  padding: 0.65rem 1rem;
  border-radius: 8px;
  margin-bottom: 1rem;
  font-size: 0.875rem;
}

.field-input,
.field-select {
  width: 100%;
  max-width: 100%;
  min-width: 0;
  padding: 0.5rem 0.75rem;
  border: 1px solid #D1D5DB;
  border-radius: 6px;
  font-size: 0.875rem;
  background: #FFFFFF;
  color: #1F2937;
  transition: all 0.2s ease;
  font-family: inherit;
  min-height: 40px;
  box-sizing: border-box;
}

.field-input:hover,
.field-select:hover {
  border-color: #9CA3AF;
}

.field-input:focus,
.field-select:focus {
  outline: none;
  border-color: #047C69;
  box-shadow: 0 0 0 3px rgba(4, 124, 105, 0.1);
}

.field-input::placeholder {
  color: #9CA3AF;
}

.field-input.input-error,
.field-select.input-error {
  border-color: #DC2626;
  background-color: #FEF2F2;
}

.helper-text {
  display: block;
  font-size: 0.75rem;
  color: #047C69;
  margin-top: 0.25rem;
  line-height: 1.4;
}

.error-message {
  display: block;
  color: #DC2626;
  font-size: 0.75rem;
  margin-top: 0.25rem;
  font-weight: 500;
  line-height: 1.3;
}

/* Radio Options - Clean inline design */
.radio-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 0.625rem;
  width: 100%;
  margin-top: 0.5rem;
}

.radio-grid-compact {
  grid-template-columns: repeat(3, minmax(0, 1fr));
}

.radio-grid.has-error .radio-option {
  border-color: #FCA5A5;
}

.radio-option {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  padding: 0.625rem 0.75rem;
  background: #FFFFFF;
  border: 1px solid #D1D5DB;
  border-radius: 6px;
  cursor: pointer;
  transition: all 0.2s ease;
  position: relative;
  min-height: 40px;
  box-sizing: border-box;
}

.radio-option:hover {
  border-color: #047C69;
  background: #F9FAFB;
}

.radio-option.radio-selected {
  border-color: #047C69;
  background: #F0FDF4;
  box-shadow: 0 0 0 1px #047C69;
}

.radio-input {
  position: absolute;
  opacity: 0;
  width: 0;
  height: 0;
}

.radio-circle {
  width: 16px;
  height: 16px;
  border-radius: 50%;
  border: 2px solid #9CA3AF;
  background: #FFFFFF;
  flex-shrink: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.2s ease;
  position: relative;
}

.radio-option:hover .radio-circle {
  border-color: #047C69;
}

.radio-option.radio-selected .radio-circle {
  border-color: #047C69;
  background: #047C69;
}

.radio-option.radio-selected .radio-circle::after {
  content: '';
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: #FFFFFF;
  position: absolute;
}

.radio-text {
  font-size: 0.8125rem;
  font-weight: 500;
  color: #374151;
  line-height: 1.3;
  flex: 1;
  word-wrap: break-word;
  overflow-wrap: break-word;
}

.radio-option.radio-selected .radio-text {
  color: #047C69;
  font-weight: 600;
}

/* Questions Container */
.questions-container {
  display: flex;
  flex-direction: column;
  gap: 1.25rem;
  padding: 0 1.5rem 1.5rem 1.5rem;
}

.question-block {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.question-helper {
  font-size: 0.75rem;
  color: #6B7280;
  line-height: 1.4;
  margin: 0 0 0.375rem 0;
  font-style: italic;
}

/* Consent Block */
.consent-block {
  margin-top: 0.75rem;
  padding-top: 1.25rem;
  border-top: 1px solid #E5E7EB;
}

.consent-label {
  display: flex;
  align-items: flex-start;
  gap: 0.625rem;
  cursor: pointer;
  font-size: 0.8125rem;
  line-height: 1.5;
  color: #374151;
}


.consent-text {
  flex: 1;
}

.mt-3 {
  margin-top: 0.75rem;
}

.sr-only {
  position: absolute;
  width: 1px;
  height: 1px;
  padding: 0;
  margin: -1px;
  overflow: hidden;
  clip: rect(0, 0, 0, 0);
  white-space: nowrap;
  border: 0;
}

/* Responsive breakpoints */
@media (max-width: 768px) {
  .demographics-form {
    gap: 1.25rem;
  }

  .section-header {
    padding: 0.875rem 1.25rem;
  }

  .fields-grid {
    padding: 1.25rem;
    gap: 0.875rem;
  }

  .radio-grid {
    gap: 0.5rem;
  }

  .questions-container {
    padding: 0 1.25rem 1.25rem 1.25rem;
    gap: 1rem;
  }

  .section-description {
    padding: 1rem 1.25rem 0 1.25rem;
  }
}

@media (max-width: 640px) {
  .demographics-form {
    gap: 1rem;
    padding-bottom: 1.5rem;
  }

  .section-header {
    padding: 0.75rem 1rem;
  }

  .section-number {
    width: 24px;
    height: 24px;
    font-size: 0.8125rem;
  }

  .section-title {
    font-size: 0.9375rem;
  }

  .fields-grid {
    grid-template-columns: minmax(0, 1fr);
    padding: 1rem;
    gap: 0.75rem;
  }

  .field-group.full-width {
    grid-column: 1 / -1;
  }

  .radio-grid {
    grid-template-columns: minmax(0, 1fr);
    gap: 0.5rem;
  }

  .radio-grid-compact {
    grid-template-columns: minmax(0, 1fr);
  }

  .radio-option {
    padding: 0.5rem 0.625rem;
  }

  .questions-container {
    padding: 0 1rem 1rem 1rem;
    gap: 1rem;
  }

  .section-description {
    padding: 1rem;
    margin-bottom: 0;
  }
}

*,
*::before,
*::after {
  box-sizing: border-box;
}

/* Consent Checkbox Styling */
.consent-checkbox {
  appearance: none;
  -webkit-appearance: none;
  width: 20px;
  height: 20px;
  border-radius: 6px;
  border: 2px solid #04907C;
  background-color: #FFFFFF;
  cursor: pointer;
  margin-top: 2px;
  flex-shrink: 0;
  position: relative;
  transition: all 0.2s ease;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.08);
}
.consent-checkbox:hover {
  border-color: #037A69;
  background-color: #F0FDFA;
}
.consent-checkbox:checked {
  background-color: #04907C;
  border-color: #04907C;
}
.consent-checkbox:checked::after {
  content: "✓";
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  color: #FFFFFF;
  font-size: 0.85rem;
  font-weight: 900;
}
.consent-checkbox:focus-visible {
  outline: 2px solid #04907C;
  outline-offset: 2px;
}
.consent-checkbox.checkbox-error {
  border-color: #EF4444;
  background-color: #FEF2F2;
}

@keyframes error-shake {
  0% { transform: translateX(0); }
  25% { transform: translateX(-6px); }
  50% { transform: translateX(6px); }
  75% { transform: translateX(-6px); }
  100% { transform: translateX(0); }
}
.shake-animation {
  animation: error-shake 0.4s ease-in-out;
  border-radius: 8px;
  box-shadow: 0 0 0 2px rgba(255, 68, 68, 0.4);
}

/* Mobile progress header */
.mobile-progress-bar {
  display: none;
}
/* Step Head Meta for Mobile Info Toggle */
.step-head-meta {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 0.5rem;
}
.step-head-meta .step-tag {
  margin-bottom: 0;
}
.mobile-info-toggle {
  display: none;
}

/* Questions List - Clean Card Style */
.questions-list { 
  display: flex; 
  flex-direction: column; 
  gap: 1rem; 
  padding-bottom: 0.5rem; 
}

/* Helper banners and notices - Clean style */
.section-liner { 
  font-size: 0.8125rem; 
  color: #6B7280; 
  background: #F9FAFB; 
  padding: 0.875rem 1.125rem; 
  border-radius: 8px; 
  border-left: 3px solid #047C69; 
  font-style: italic;
  line-height: 1.5;
  margin-bottom: 0.75rem;
}

.supplier-definition-banner { 
  font-size: 0.8125rem; 
  color: #374151; 
  background: #F9FAFB; 
  padding: 0.875rem 1.125rem; 
  border-radius: 8px; 
  border: 1px solid #E5E7EB; 
  font-style: italic;
  line-height: 1.5;
  margin-bottom: 0.875rem;
}

.supplier-definition-banner strong {
  color: #1F2937;
  font-weight: 700;
  font-style: normal;
}

/* Gating blocks - Clean card style */
.gating-block { 
  background: #FFFFFF; 
  padding: 1.25rem 1.5rem; 
  border-radius: 8px; 
  border: 1px solid #E5E7EB;
  margin-bottom: 1rem;
}

.leading-gating-block { 
  border-color: #047C69; 
  border-width: 2px; 
  background: #F0FDF4;
}

.gating-eligibility-label {
  font-size: 0.6875rem; 
  font-weight: 800; 
  text-transform: uppercase; 
  letter-spacing: 0.1em;
  color: #047C69; 
  font-family: 'Fraunces', serif;
  margin-bottom: 0.625rem;
}

.gating-guidance {
  font-size: 0.8125rem;
  color: #6B7280;
  line-height: 1.5;
  margin: 0.875rem 0 0;
  font-style: italic;
  border-top: 1px solid #E5E7EB;
  padding-top: 0.875rem;
}

.gating-confirmed-badge {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  background: #F0FDF4;
  border: 1.5px solid #86EFAC;
  border-radius: 8px;
  padding: 0.75rem 1rem;
}

.gating-confirmed-check {
  font-size: 0.75rem;
  font-weight: 800;
  color: #FFFFFF;
  background: #047C69;
  width: 20px;
  height: 20px;
  border-radius: 50%;
  display: grid;
  place-items: center;
  flex-shrink: 0;
}

.gating-confirmed-text {
  font-size: 0.8125rem;
  color: #1F2937;
  font-weight: 600;
  flex: 1;
  line-height: 1.4;
}

.gating-change-btn {
  font-size: 0.75rem;
  font-weight: 700;
  color: #047C69;
  background: #FFFFFF;
  border: 1.5px solid #047C69;
  border-radius: 6px;
  padding: 0.375rem 0.875rem;
  cursor: pointer;
  flex-shrink: 0;
  transition: all 0.2s ease;
}

.gating-change-btn:hover {
  background: #047C69;
  color: #FFFFFF;
}

.section-skipped-notice {
  display: flex; 
  align-items: flex-start; 
  gap: 1rem;
  background: #F9FAFB; 
  border: 1px solid #E5E7EB; 
  border-radius: 8px;
  padding: 1.25rem 1.5rem; 
  color: #6B7280;
}

.section-skipped-notice .skipped-heading { 
  font-weight: 700; 
  color: #1F2937; 
  display: block; 
  margin-bottom: 0.375rem; 
}

.section-skipped-notice p { 
  margin: 0; 
  font-size: 0.8125rem; 
  line-height: 1.5; 
  color: #6B7280; 
}

.section-skipped-notice strong { 
  color: #1F2937; 
  font-weight: 700; 
}

.skipped-notice-icon { 
  font-size: 1.5rem; 
  color: #9CA3AF; 
  flex-shrink: 0; 
  line-height: 1; 
  margin-top: 0.125rem; 
}

.how-to-intro {
  background: #FFFFFF;
  border: 1px solid #E5E7EB;
  border-left: 3px solid #047C69;
  border-radius: 8px;
  padding: 1.125rem 1.375rem;
  margin-bottom: 0.875rem;
}

.how-to-intro h3 {
  font-size: 0.8125rem; 
  font-weight: 800; 
  color: #047C69;
  text-transform: uppercase; 
  letter-spacing: 0.06em;
  margin-bottom: 0.625rem; 
  font-family: 'Fraunces', serif;
}

.how-to-intro p {
  font-size: 0.875rem; 
  line-height: 1.5; 
  color: #374151;
  margin: 0;
}

.q-block {
  background: #FFFFFF;
  border: 1px solid #E5E7EB;
  border-radius: 8px;
  padding: 1.25rem 1.5rem;
  box-sizing: border-box;
  transition: box-shadow 0.2s ease;
}

.q-block:hover {
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
}

.q-block:last-child { 
  padding-bottom: 1.25rem; 
}

.q-header-row { 
  display: flex; 
  align-items: center; 
  gap: 0.625rem; 
  margin-bottom: 0.625rem; 
}

.q-number { 
  font-size: 0.6875rem; 
  font-weight: 800; 
  color: #047C69; 
  background: #F0FDF4; 
  border: 1.5px solid #047C69; 
  display: inline-block; 
  padding: 0.25rem 0.625rem; 
  border-radius: 6px; 
  letter-spacing: 0.06em; 
  font-family: 'Fraunces', serif; 
}

.q-short { 
  font-size: 0.8125rem; 
  font-weight: 700; 
  color: #1F2937; 
  font-family: 'Fraunces', serif; 
  letter-spacing: -0.01em; 
}

.q-text { 
  font-size: 0.875rem; 
  font-weight: 500; 
  color: #374151; 
  line-height: 1.5; 
  margin-bottom: 0.875rem; 
}

.options { 
  display: flex; 
  gap: 0.625rem; 
  flex-wrap: wrap; 
}

.opt-btn {
  padding: 0.6rem 1rem; 
  border-radius: 8px;
  border: 1px solid #D1D5DB; 
  background: #FFFFFF;
  font-size: 0.85rem; 
  font-weight: 500; 
  cursor: pointer; 
  color: #374151;
  transition: all 0.2s ease;
  min-height: 44px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  touch-action: manipulation;
}

.opt-btn:hover { 
  border-color: #047C69; 
  color: #047C69;
  background: #F9FAFB;
}

.opt-btn.selected { 
  background: #047C69; 
  color: #FFFFFF; 
  border-color: #047C69; 
  font-weight: 600; 
  box-shadow: 0 0 0 1px #047C69;
}

/* Navigation */
.step-nav { display: flex; align-items: center; justify-content: space-between; width: 100%; gap: 0.5rem; }
.step-nav-mid { display: flex; gap: 0.5rem; align-items: center; }
.btn-back {
  background: transparent; border: 1.5px solid var(--border); border-radius: 99px;
  padding: 0.7rem 1.6rem; font-size: 0.9rem; font-weight: 600;
  cursor: pointer; color: var(--c-primary-dark); transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1);
  font-family: var(--font-body);
}
.btn-back:hover { background: rgba(22, 16, 87, 0.05); transform: translateY(-1px); }
.btn-start-fresh {
  background: transparent; color: var(--text-muted); border: 1.5px solid var(--border); 
  padding: 0.5rem 1.1rem; border-radius: 99px; font-weight: 600; font-family: var(--font-body);
  cursor: pointer; transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1);
  font-size: 0.85rem;
}
.btn-start-fresh:hover { background: rgba(22, 16, 87, 0.05); color: var(--c-primary-dark); }
.btn-auto-fill {
  background: #FFA500; color: var(--c-white); border: 1.5px solid #FF8C00; 
  padding: 0.5rem 1.1rem; border-radius: 99px; font-weight: 600; font-family: var(--font-body);
  box-shadow: 0 2px 8px rgba(255, 140, 0, 0.3); cursor: pointer; transition: all 0.15s;
  font-size: 0.85rem;
}
.btn-auto-fill:hover { transform: translateY(-1px); background: #FFB52E; }
.btn-next {
  background: var(--c-primary-dark); color: var(--c-white); border: none; border-radius: 99px;
  padding: 0.75rem 2.25rem; font-size: 0.95rem; font-weight: 700;
  cursor: pointer; transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1); font-family: var(--font-body);
  box-shadow: 0 4px 14px rgba(22, 16, 87, 0.25);
  display: inline-flex; align-items: center; justify-content: center; gap: 0.5rem;
}
.btn-next:hover { transform: translateY(-2px); box-shadow: 0 6px 20px rgba(22, 16, 87, 0.35); background: #0f0a42; }
.btn-submit {
  background: var(--c-primary-dark); color: var(--c-white); border: none; border-radius: 99px;
  padding: 0.75rem 2.25rem; font-size: 0.95rem; font-weight: 700;
  cursor: pointer; transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1); font-family: var(--font-body);
  box-shadow: 0 4px 14px rgba(22, 16, 87, 0.25);
  display: inline-flex; align-items: center; justify-content: center; gap: 0.5rem;
}
.btn-submit:hover:not(:disabled) { transform: translateY(-2px); box-shadow: 0 6px 20px rgba(22, 16, 87, 0.35); background: #0f0a42; }
.btn-submit:disabled { opacity: 0.5; cursor: not-allowed; box-shadow: none; }

/* Footer */
.form-footer {
  flex-shrink: 0;
  display: flex; align-items: center; justify-content: flex-end;
  padding: 0.5rem 5.5rem 0.75rem 2rem; /* right padding clears the fixed accessibility button (48px + 20px margin) */
  border-top: 1px solid rgba(0,0,0,0.08);
  gap: 1rem;
}
.admin-link-small { color: #bbb; font-size: 0.8rem; text-decoration: none; }
.admin-link-small:hover { color: var(--c-primary-dark); }

/* Dev toolbar — fixed bottom-left, clear of the accessibility panel (bottom-right) */
.dev-toolbar {
  position: fixed;
  bottom: 16px;
  left: 16px;
  display: flex;
  align-items: center;
  gap: 0.5rem;
  z-index: 900;
}
.dev-btn {
  height: 36px;
  padding: 0 1rem;
  border-radius: 99px;
  font-size: 0.78rem;
  font-weight: 700;
  font-family: 'DM Sans', sans-serif;
  cursor: pointer;
  border: 2px solid var(--c-primary-dark);
  transition: transform 0.12s, box-shadow 0.12s;
  white-space: nowrap;
}
.dev-btn--fill {
  background: var(--c-primary-dark);
  color: var(--c-accent);
  box-shadow: 3px 3px 0 var(--c-accent);
}
.dev-btn--fill:hover { transform: translate(-2px,-2px); box-shadow: 5px 5px 0 var(--c-accent); }
.dev-btn--fresh {
  background: #fff;
  color: var(--c-primary-dark);
  box-shadow: 3px 3px 0 var(--c-primary-dark);
}
.dev-btn--fresh:hover { transform: translate(-2px,-2px); box-shadow: 5px 5px 0 var(--c-primary-dark); }

/* Success */
.success-wrap {
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 2.5rem 1.5rem;
  background: var(--bg, #FAFAF8);
  width: 100%;
  height: 100%;
  min-height: 100%;
  overflow-y: auto;
  -webkit-overflow-scrolling: touch;
  box-sizing: border-box;
}

.success-box {
  background: var(--c-white, #FFFFFF);
  border-radius: 20px;
  padding: 3.5rem 3rem;
  text-align: center;
  border: 1px solid rgba(22, 16, 87, 0.08);
  box-shadow: 0 12px 40px rgba(22, 16, 87, 0.06);
  max-width: 580px;
  width: 100%;
  box-sizing: border-box;
  margin: auto;
}

.success-icon {
  width: 64px;
  height: 64px;
  background: #E6F4F1;
  color: var(--c-accent, #04907C);
  border: 2px solid var(--c-accent, #04907C);
  border-radius: 50%;
  display: inline-grid;
  place-items: center;
  font-size: 1.8rem;
  font-weight: 700;
  margin-bottom: 1.5rem;
}

.success-box h2 {
  font-size: 1.75rem;
  font-weight: 800;
  color: var(--c-primary-dark, #161057);
  margin-bottom: 0.85rem;
  font-family: 'Fraunces', serif;
  letter-spacing: -0.02em;
  line-height: 1.25;
}

.success-lead {
  font-size: 1.05rem;
  font-weight: 600;
  color: #047C69;
  margin-bottom: 1rem !important;
}

.success-box p {
  color: #475569;
  line-height: 1.65;
  font-size: 0.95rem;
  margin-bottom: 1.15rem;
  font-family: var(--font-body);
}

.success-box p:last-child {
  margin-bottom: 0;
}

.success-confidential-note {
  margin-top: 1.5rem;
  padding: 0.85rem 1.25rem;
  background: #F8FAFC;
  border: 1px solid #E2E8F0;
  border-radius: 12px;
  font-size: 0.85rem;
  color: #64748B;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
  line-height: 1.45;
}

.success-actions {
  display: flex;
  gap: 0.75rem;
  justify-content: center;
  margin-top: 1.75rem;
  flex-wrap: wrap;
}

.btn-success-action {
  background: var(--c-primary-dark, #161057);
  color: #FFFFFF !important;
  padding: 0.75rem 1.6rem;
  border-radius: 99px;
  font-weight: 700;
  font-size: 0.9rem;
  text-decoration: none;
  transition: all 0.15s ease;
  border: 2px solid var(--c-primary-dark, #161057);
  display: inline-flex;
  align-items: center;
}

.btn-success-action:hover {
  background: #04907C;
  border-color: #04907C;
  transform: translateY(-2px);
}

.btn-success-action.btn-outline {
  background: transparent;
  color: var(--c-primary-dark, #161057) !important;
  border: 2px solid var(--c-primary-dark, #161057);
}

.btn-success-action.btn-outline:hover {
  background: rgba(22, 16, 87, 0.05);
  color: var(--c-primary-dark, #161057) !important;
}

/* Feedback Form (Final Step) */
.feedback-form {
  margin-top: 1rem;
  margin-bottom: 2rem;
}

.feedback-card {
  background: #FFFFFF;
  border: 1px solid rgba(22, 16, 87, 0.08);
  border-radius: 16px;
  padding: 2rem;
  box-shadow: 0 4px 16px rgba(22, 16, 87, 0.03);
}

.feedback-label {
  display: block;
  font-size: 1.1rem;
  font-weight: 700;
  color: var(--c-primary-dark, #161057);
  margin-bottom: 0.5rem;
  font-family: 'Fraunces', serif;
}

.feedback-hint {
  font-size: 0.9rem;
  color: #64748B;
  line-height: 1.5;
  margin-bottom: 1.25rem;
}

.feedback-textarea {
  width: 100%;
  box-sizing: border-box;
  padding: 1rem 1.25rem;
  border: 2px solid #E2E8F0;
  border-radius: 12px;
  font-size: 0.95rem;
  line-height: 1.6;
  color: #1E293B;
  font-family: inherit;
  resize: vertical;
  min-height: 140px;
  transition: border-color 0.15s ease, box-shadow 0.15s ease;
  background: #FDFDFD;
}

.feedback-textarea:focus {
  outline: none;
  border-color: #04907C;
  box-shadow: 0 0 0 3px rgba(4, 144, 124, 0.12);
  background: #FFFFFF;
}

.feedback-char-count {
  text-align: right;
  font-size: 0.8rem;
  color: #94A3B8;
  margin-top: 0.5rem;
}

@media (max-width: 600px) {
  .feedback-card {
    padding: 1.25rem 1rem;
  }
  .success-actions {
    flex-direction: column;
    width: 100%;
  }
  .btn-success-action {
    width: 100%;
    justify-content: center;
    box-sizing: border-box;
  }
}

@media (max-width: 640px) {
  .success-wrap {
    padding: 1.5rem 1rem max(3.5rem, calc(env(safe-area-inset-bottom, 20px) + 2rem));
    align-items: flex-start;
  }

  .success-box {
    padding: 2.25rem 1.5rem;
    border-radius: 16px;
    margin: auto 0;
  }

  .success-icon {
    width: 54px;
    height: 54px;
    font-size: 1.5rem;
    margin-bottom: 1.15rem;
  }

  .success-box h2 {
    font-size: 1.45rem;
  }

  .success-lead {
    font-size: 0.98rem;
  }

  .success-box p {
    font-size: 0.88rem;
    line-height: 1.6;
    margin-bottom: 1rem;
  }
}

.alert { padding: 0.75rem 1rem; border-radius: 8px; font-size: 0.875rem; margin-bottom: 0.75rem; word-break: break-word; }
.alert-error { background: #FFF0F0; color: #C0392B; border: 1px solid #FFCACA; }

@media (max-width: 900px) {
  .instr-layout {
    grid-template-columns: 1fr;
  }
  .instr-right {
    display: none; /* hide section descriptions on small screens to save space */
  }
  .step-wrap { padding: 0.75rem 0.75rem 0.5rem; }
  .step-layout {
    grid-template-columns: 1fr;
    gap: 0;
    max-width: 100%;
  }
  .progress-sidebar {
    display: none;
  }
  .mobile-progress-bar {
    display: block;
    padding: 1.25rem 1.75rem 0.5rem;
    background: var(--c-white);
    border-bottom: 1px solid #E2DDD4;
  }
  .mobile-progress-info {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 0.4rem;
  }
  .mobile-phase {
    font-size: 0.78rem;
    font-weight: 800;
    color: var(--c-accent);
    font-family: 'Fraunces', serif;
  }
  .mobile-count {
    font-size: 0.72rem;
    font-weight: 700;
    color: #888;
  }
  .mobile-progress-track {
    height: 6px;
    background: #E2DDD4;
    border-radius: 99px;
    overflow: hidden;
    border: 1.5px solid var(--c-border);
  }
  .mobile-progress-fill {
    height: 100%;
    background: linear-gradient(90deg, var(--c-accent), #20C0B0);
    border-radius: 99px;
    transition: width 0.45s ease;
  }

  .step-center {
    grid-template-columns: 1fr;
    grid-template-rows: auto auto;
    gap: 0.75rem;
  }
  .step-aside {
    display: none;
  }
  /* On steps 0 & 1: show aside panel ABOVE the form card (app info → form) */
  .step-aside:not(.step-aside--hidden) {
    display: block;
    order: -1;         /* ← appears before step-main in visual order */
    height: auto;
    max-height: 420px;
    overflow-y: auto;
    border-radius: 16px;
    -ms-overflow-style: none;
    scrollbar-width: none;
  }
  .step-aside:not(.step-aside--hidden)::-webkit-scrollbar { display: none; }
  .step-aside.mobile-show {
    display: block;
    order: -1;
    height: auto;
    max-height: 38vh;
    overflow-y: auto;
    margin-bottom: 0.5rem;
  }
  .step-aside--hidden {
    display: none !important;
  }
  .step-main {
    min-height: 0;
  }
  .step-card-head { padding: 1.5rem 1.75rem 0; }
  .questions-scroll { padding: 1rem 1.75rem 1.5rem; }
  .aside-title { font-size: 1.2rem; }
  .aside-summary { font-size: 0.85rem; }
  
  .mobile-info-toggle {
    display: inline-flex;
    align-items: center;
    background: transparent;
    color: var(--c-accent);
    border: none;
    box-shadow: none;
    font-size: 0.75rem;
    font-weight: 700;
    cursor: pointer;
    text-decoration: underline;
    text-underline-offset: 3px;
    padding: 0;
    font-family: var(--font-body);
  }
  .mobile-info-toggle:hover {
    color: var(--c-primary-light);
  }
}

@media (max-width: 480px) {
  /* Hide text on tiny screens — keep just the logo image */
  .form-logo-name { display: none; }
}

@media (max-width: 600px) {
  .fields-grid { grid-template-columns: 1fr; }
  .radio-card-grid { grid-template-columns: 1fr; }
  .radio-card-grid--compact { grid-template-columns: 1fr; }
}

/* Tablet breakpoint for better two-column layout */
@media (min-width: 601px) and (max-width: 900px) {
  .fields-grid {
    gap: 0.6rem;
    row-gap: 0.7rem;
  }
  
  .radio-card-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 600px) {
  .demo-section { padding: 0; border-radius: 0; border: none; background: transparent; }
  .step-wrap { padding: 0.75rem 0.5rem 0.5rem; }
  .form-header { padding: 0.85rem 1rem; }
  
  .mobile-progress-bar {
    padding: 1.25rem 1.25rem 0.5rem;
  }
  .step-card-head { padding: 1.25rem 1.25rem 0; }
  .step-card-head h1 { font-size: 1.25rem; }
  .questions-scroll { padding: 1rem 1.25rem 1.25rem; }
  .q-text { font-size: 0.88rem; line-height: 1.45; }
  
  .step-tag {
    font-size: 0.65rem;
    padding: 0.15rem 0.55rem;
    border-width: 1px;
    margin-bottom: 0;
  }

  .options {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 0.5rem;
    width: 100%;
  }
  .opt-btn {
    width: 100%;
    text-align: center;
    padding: 0.5rem;
    font-size: 0.8rem;
    border-radius: 8px;
  }
  
  .step-actions {
    padding: 0.75rem 1.25rem;
  }
  .step-nav {
    flex-wrap: wrap;
    gap: 0.5rem;
    row-gap: 0.5rem;
  }
  /* On mobile: mid group (Start Fresh + Save) takes full width above back/next */
  .step-nav-mid {
    order: -1;
    width: 100%;
    justify-content: center;
    gap: 0.4rem;
  }
  .btn-back, .btn-next, .btn-submit, .save-continue-container :deep(.btn),
  .save-continue-container :deep(.btn-green) {
    min-height: 44px;
    height: auto;
    padding: 0.55rem 0.85rem;
    font-size: 0.85rem;
    font-weight: 700;
    border-radius: 8px;
    border: 1.5px solid var(--c-border);
    box-shadow: 2px 2px 0 rgba(4, 144, 124, 0.3);
    display: inline-flex;
    align-items: center;
    justify-content: center;
    margin: 0;
  }
  .btn-back {
    flex: 1;
    min-width: 70px;
    max-width: 90px;
  }
  .btn-start-fresh {
    flex: 1;
    min-height: 44px;
    height: auto;
    padding: 0.55rem 0.85rem;
    font-size: 0.85rem;
    border-radius: 8px;
    border: 1.5px solid var(--c-border);
    box-shadow: 2px 2px 0 rgba(4, 144, 124, 0.3);
  }
  .save-continue-container {
    flex: 1.8;
    display: inline-block;
    width: auto;
  }
  .save-continue-container :deep(.btn) {
    width: 100%;
    min-height: 44px;
  }
  .btn-next, .btn-submit {
    flex: 1.4;
    min-width: 95px;
    box-shadow: 2px 2px 0 rgba(4, 144, 124, 0.3);
  }

  .form-footer {
    padding: 0.4rem 1rem 0.5rem;
    justify-content: flex-end;
    align-items: center;
  }
  .dev-btn {
    min-height: 36px;
    padding: 0 0.75rem;
    font-size: 0.72rem;
  }
}

@media (max-width: 480px) {
  .options {
    grid-template-columns: 1fr;
    gap: 0.45rem;
  }
  .opt-btn {
    min-height: 44px;
    padding: 0.65rem 0.85rem;
    font-size: 0.85rem;
    text-align: center;
    width: 100%;
  }
  .step-actions {
    padding: 0.65rem 0.85rem;
  }
  .step-nav {
    flex-direction: column;
    align-items: stretch;
    gap: 0.5rem;
  }
  .step-nav-mid {
    order: 0;
    width: 100%;
    display: flex;
    flex-direction: column;
  }
  .btn-back, .btn-next, .btn-submit, .btn-start-fresh, .save-continue-container {
    width: 100%;
    max-width: 100%;
    min-height: 44px;
  }
}
/* ── Intro screen (step 0) ─────────────────────────────── */
.intro-screen {
  display: flex;
  flex-direction: column;
  gap: 1.1rem;
  padding: 0.25rem 0 0.5rem;
}
.intro-stats {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 0.75rem;
  margin-bottom: 0.25rem;
}
.intro-stat {
  background: rgba(4, 144, 124, 0.06);
  border: 1.5px solid rgba(4, 144, 124, 0.18);
  border-radius: 12px;
  padding: 0.85rem 0.65rem;
  display: flex;
  flex-direction: column;
  align-items: center;
  text-align: center;
  gap: 0.25rem;
}
.intro-stat-num {
  font-size: 1.4rem;
  font-weight: 900;
  color: var(--c-accent);
  font-family: 'Fraunces', serif;
  line-height: 1;
}
.intro-stat-label {
  font-size: 0.7rem;
  font-weight: 600;
  color: #666;
  line-height: 1.3;
}
.intro-body {
  font-size: 1.02rem;
  line-height: 1.7;
  color: #374151;
  margin: 0 0 1.25rem 0;
  font-family: var(--font-body);
}
.intro-points {
  display: flex;
  flex-direction: column;
  gap: 0.6rem;
  background: rgba(4, 144, 124, 0.04);
  border-left: 3px solid var(--c-accent);
  border-radius: 0 8px 8px 0;
  padding: 0.85rem 1rem;
}
.intro-point {
  display: flex;
  gap: 0.5rem;
  align-items: flex-start;
  font-size: 0.875rem;
  line-height: 1.5;
  color: #444;
}
.intro-point-arrow {
  color: var(--c-accent);
  font-weight: 800;
  flex-shrink: 0;
  margin-top: 0.05rem;
}

/* Instructions screen */

.instructions-screen {
  width: 100%;
  max-width: 1360px;
  margin: 0 auto;
  padding: 1.5rem 0 1.25rem;
}

.instr-layout {
  display: grid;
  grid-template-columns: 380px 1fr;
  gap: 2.25rem;
  align-items: start;
}

/* Left Guide Card */
.instr-left-card {
  background: linear-gradient(180deg, #F6FAF9 0%, #EDF6F4 100%);
  border: 1.5px solid #DFEDE9;
  border-radius: 18px;
  padding: 2.1rem 1.85rem;
  position: relative;
  overflow: hidden;
  display: flex;
  flex-direction: column;
  box-shadow: 0 4px 20px rgba(4, 144, 124, 0.04);
}


.instr-card-title {
  font-family: 'Fraunces', serif;
  font-size: 1.85rem;
  font-weight: 700;
  color: var(--c-primary-dark, #161057);
  margin: 0 0 0.45rem;
  letter-spacing: -0.015em;
  line-height: 1.2;
}

.instr-card-subtitle {
  font-size: 0.92rem;
  color: #64748B;
  margin: 0 0 1.75rem;
  line-height: 1.45;
}

.instr-points-list {
  display: flex;
  flex-direction: column;
  position: relative;
  z-index: 2;
}

.instr-point-item {
  display: flex;
  gap: 1rem;
  align-items: flex-start;
}

.instr-point-icon {
  width: 38px;
  height: 38px;
  border-radius: 50%;
  background: #E6F7F5;
  border: 1.5px solid rgba(4, 144, 124, 0.25);
  color: var(--c-accent, #04907C);
  display: grid;
  place-items: center;
  flex-shrink: 0;
  margin-top: 2px;
}

.instr-point-text {
  font-size: 0.9rem;
  color: #334155;
  line-height: 1.55;
  margin: 0;
  flex: 1;
}

.instr-point-text strong {
  color: #0F172A;
  font-weight: 700;
}

.instr-point-divider {
  height: 1px;
  background: #E1EBE7;
  margin: 1.15rem 0;
}

/* Response options example box */
.instr-example-box {
  margin-top: 1.6rem;
  background: rgba(255, 255, 255, 0.92);
  border: 1px solid #DCECE7;
  border-radius: 12px;
  padding: 1.15rem 1.15rem;
  position: relative;
  z-index: 2;
  backdrop-filter: blur(8px);
  box-shadow: 0 2px 8px rgba(4, 144, 124, 0.04);
}

.instr-example-label {
  display: block;
  font-size: 0.75rem;
  font-weight: 600;
  color: #64748B;
  margin-bottom: 0.45rem;
  letter-spacing: 0.01em;
}

.instr-respond-sub {
  font-size: 0.8125rem;
  color: #475569;
  margin: 0 0 0.75rem;
  line-height: 1.4;
}

.instr-criteria-list {
  display: flex;
  flex-direction: column;
  gap: 0.45rem;
  margin-bottom: 0.9rem;
}

.instr-criteria-item {
  display: flex;
  align-items: center;
  gap: 0.6rem;
}

.instr-opt-badge {
  font-size: 0.75rem;
  font-weight: 700;
  padding: 0.18rem 0.6rem;
  border-radius: 99px;
  border: 1.5px solid;
  min-width: 66px;
  text-align: center;
  flex-shrink: 0;
  display: inline-block;
  line-height: 1.3;
}

.instr-opt-badge.opt-yes {
  background: #F0FDF4;
  border-color: #86EFAC;
  color: #166534;
}

.instr-opt-badge.opt-partially {
  background: #FFFBEB;
  border-color: #FCD34D;
  color: #92400E;
}

.instr-opt-badge.opt-no {
  background: #FEF2F2;
  border-color: #FCA5A5;
  color: #991B1B;
}

.instr-opt-badge.opt-not-sure {
  background: #F5F3FF;
  border-color: #C4B5FD;
  color: #5B21B6;
}

.instr-criteria-desc {
  font-size: 0.8125rem;
  color: #334155;
  line-height: 1.35;
}

.instr-privacy-note {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  font-size: 0.75rem;
  color: #64748B;
  line-height: 1.4;
}

.instr-privacy-note svg {
  flex-shrink: 0;
  color: #64748B;
}

.instr-botanical-bg {
  position: absolute;
  right: -15px;
  bottom: -20px;
  width: 140px;
  height: 140px;
  pointer-events: none;
  z-index: 1;
}

/* Right Section */
.instr-right {
  display: flex;
  flex-direction: column;
  margin-top: 1.5rem;
}

.instr-right-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  margin-bottom: 1.35rem;
  gap: 1.5rem;
}

.instr-right-header-left {
  flex: 1;
}

.instr-right-badge {
  font-size: 0.7rem;
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: 0.09em;
  color: var(--c-accent, #04907C);
  display: block;
  margin-bottom: 0.3rem;
  font-family: 'Fraunces', serif;
}

.instr-right-title {
  font-family: 'Fraunces', serif;
  font-size: 1.85rem;
  font-weight: 700;
  color: var(--c-primary-dark, #161057);
  margin: 0;
  letter-spacing: -0.015em;
  line-height: 1.2;
}

.instr-right-meta {
  font-size: 0.88rem;
  color: #334155;
  line-height: 1.55;
  max-width: 100%;
  text-align: left;
  margin: 0.5rem 0 0 0;
  font-weight: 500;
}

/* 8 Segments 2-Column Grid */
.instr-desc-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 1rem 1.15rem;
}

.instr-segment-card {
  display: flex;
  align-items: center;
  gap: 1rem;
  background: var(--c-white, #FFFFFF);
  border: 1.5px solid #EDE8E1;
  border-radius: 14px;
  padding: 1.15rem 1.2rem;
  box-shadow: 0 1px 4px rgba(0, 0, 0, 0.02);
  transition: border-color 0.2s ease, box-shadow 0.2s ease;
  position: relative;
  cursor: default;
}

.instr-segment-card:hover {
  border-color: #CBD5E1;
  box-shadow: 0 2px 6px rgba(0, 0, 0, 0.04);
}

.instr-seg-badge {
  width: 44px;
  height: 44px;
  border-radius: 50%;
  background: #E8F7F5;
  color: var(--c-accent, #04907C);
  font-family: 'Fraunces', serif;
  font-weight: 800;
  font-size: 0.95rem;
  display: grid;
  place-items: center;
  flex-shrink: 0;
}

.instr-seg-content {
  flex: 1;
  min-width: 0;
}

.instr-seg-title {
  font-family: 'Fraunces', serif;
  font-size: 0.98rem;
  font-weight: 700;
  color: var(--c-primary-dark, #161057);
  margin: 0 0 0.25rem;
  line-height: 1.3;
}

.instr-seg-summary {
  font-size: 0.78rem;
  color: #64748B;
  margin: 0;
  line-height: 1.45;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.instr-seg-arrow {
  display: none;
}

@media (max-width: 1140px) {
  .instr-layout {
    grid-template-columns: 1fr;
    gap: 1.75rem;
  }
  .instr-right-header {
    flex-direction: column;
    align-items: flex-start;
    gap: 0.5rem;
  }
  .instr-right-meta {
    text-align: left;
    max-width: 100%;
  }
}

@media (max-width: 720px) {
  .instr-desc-grid {
    grid-template-columns: 1fr;
  }
}

/* =========================================================
   UNIFIED PAGE LAYOUT (Steps 2+)
   ========================================================= */

.unified-page {
  width: 100%;
  flex: 1;
  height: 100%;
  max-height: 100%;
  min-height: 0;
  display: flex;
  flex-direction: column;
  background: var(--bg, #FAFAF8);
  overflow-y: auto;
  overflow-x: hidden;
  scroll-behavior: smooth;
  -webkit-overflow-scrolling: touch;
}

.unified-content {
  flex: 1;
  padding: 0;
  max-width: 100%;
  margin: 0;
  width: 100%;
  overflow: visible;
  min-height: 0;
  display: flex;
  flex-direction: column;
}

.unified-card {
  background: transparent;
  border-radius: 0;
  border: none;
  overflow: visible;
  display: flex;
  flex-direction: column;
  flex: 1;
  min-height: 0;
}

.step-card-head {
  flex-shrink: 0;
  padding: 1.5rem 3rem 1rem;
  background: var(--bg, #FAFAF8);
}

.questions-scroll {
  flex: 1;
  overflow: visible !important;
  padding: 0 1.5rem max(4.5rem, calc(env(safe-area-inset-bottom, 24px) + 3rem));
  background: var(--bg, #FAFAF8);
  min-height: 0;
}

/* Responsive for unified layout */
@media (max-width: 1080px) {
  .step-card-head {
    padding: 1.25rem 1.5rem 0.75rem;
  }
  
  .questions-scroll {
    padding: 0 1.5rem max(4.5rem, calc(env(safe-area-inset-bottom, 24px) + 3rem));
  }
}

@media (max-width: 640px) {
  .step-card-head {
    padding: 1rem 1.25rem 0.75rem;
  }
  
  .questions-scroll {
    padding: 0 1.25rem max(5.5rem, calc(env(safe-area-inset-bottom, 24px) + 4rem));
  }
}

/* =========================================================
   PAGE FADE TRANSITIONS
   ========================================================= */

.page-fade-enter-active,
.page-fade-leave-active {
  transition: opacity 0.3s ease, transform 0.3s ease;
}

.page-fade-enter-from {
  opacity: 0;
  transform: translateY(10px);
}

.page-fade-leave-to {
  opacity: 0;
  transform: translateY(-10px);
}

.page-fade-enter-to,
.page-fade-leave-from {
  opacity: 1;
  transform: translateY(0);
}



/* ==========================================================================
   WHY THIS MATTERS VIBE EXTENSION FOR AUDIT FORM PAGES (RESPONSIVE & POLISHED)
   ========================================================================== */

/* Unified Container & Page */
.unified-page {
  background: var(--bg, #FAFAF8) !important;
  width: 100% !important;
  flex: 1 !important;
  height: 100% !important;
  max-height: 100% !important;
  min-height: 0 !important;
  overflow: hidden !important;
  display: flex !important;
  flex-direction: column !important;
}

.unified-content {
  flex: 1 !important;
  min-height: 0 !important;
  display: flex !important;
  flex-direction: column !important;
  padding: 1.25rem clamp(16px, 3.5vw, 48px) 0 !important;
  max-width: 1440px !important;
  margin: 0 auto !important;
  width: 100% !important;
  box-sizing: border-box !important;
  overflow-y: auto !important;
  overflow-x: hidden !important;
  scroll-behavior: smooth !important;
  -webkit-overflow-scrolling: touch !important;
  gap: 1.25rem !important;
}

/* Card Container (Clean flow like Why This Matters) */
.unified-card {
  background: transparent !important;
  border: none !important;
  border-radius: 0 !important;
  box-shadow: none !important;
  overflow: visible !important;
  width: 100% !important;
  display: flex !important;
  flex-direction: column !important;
  gap: 1.25rem !important;
}

/* Step Card Header: Independent Crisp White Card */
.step-card-head {
  padding: 1.75rem clamp(1.25rem, 3vw, 2.5rem) 1.5rem !important;
  background: #FFFFFF !important;
  border: 1.5px solid rgba(22, 16, 87, 0.08) !important;
  border-radius: 16px !important;
  box-shadow: 0 4px 16px rgba(22, 16, 87, 0.03) !important;
  margin-bottom: 0 !important;
}

.step-tag {
  display: inline-flex !important;
  align-items: center !important;
  gap: 6px !important;
  font-size: 0.6875rem !important;
  font-weight: 700 !important;
  padding: 0.25rem 0.75rem !important;
  border-radius: 99px !important;
  text-transform: uppercase !important;
  letter-spacing: 0.06em !important;
  margin-bottom: 0.65rem !important;
  font-family: var(--font-body) !important;
}

.step-tag.tag-purple {
  background: #EDE9FE !important;
  color: #6D28D9 !important;
  border: 1.5px solid #C4B5FD !important;
}

.step-tag.tag-teal {
  background: #CCFBF1 !important;
  color: #0F766E !important;
  border: 1.5px solid #5EEAD4 !important;
}

.step-tag-dot {
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: currentColor;
  opacity: 0.75;
}

.h1-navy {
  font-family: 'Fraunces', serif !important;
  font-size: 1.65rem !important;
  font-weight: 800 !important;
  color: #161057 !important;
  letter-spacing: -0.02em !important;
  line-height: 1.2 !important;
  margin: 0 0 0.4rem 0 !important;
}

.step-sub {
  color: #64748B !important;
  font-size: 0.88rem !important;
  line-height: 1.55 !important;
  margin: 0 !important;
}

.step-sub-inline {
  color: #64748B !important;
  font-size: 0.84rem !important;
}

/* Questions Scroll Area: Clean Flow Without Awkward Insets */
.questions-scroll {
  padding: 0 !important;
  background: transparent !important;
  overflow: visible !important;
  display: flex !important;
  flex-direction: column !important;
  gap: 1.25rem !important;
}

/* Demographics Section Cards (Step 2) */
.demographics-form {
  display: flex !important;
  flex-direction: column !important;
  gap: 1.25rem !important;
  width: 100% !important;
  padding-bottom: 0 !important;
}

.section-card {
  background: #FFFFFF !important;
  border: 1.5px solid rgba(22, 16, 87, 0.08) !important;
  border-radius: 16px !important;
  box-shadow: 0 4px 16px rgba(22, 16, 87, 0.03) !important;
  overflow: visible !important;
  margin-bottom: 0 !important;
  position: relative !important;
}

.demographics-form .section-card:nth-of-type(1) {
  z-index: 20 !important;
}

.demographics-form .section-card:nth-of-type(2) {
  z-index: 10 !important;
}

.field-group:has(.is-open),
.field-group:focus-within {
  position: relative !important;
  z-index: 40 !important;
}

.section-header {
  display: flex !important;
  align-items: center !important;
  gap: 0.85rem !important;
  padding: 1.15rem 1.75rem !important;
  background: #FFFFFF !important;
  border-bottom: 1px solid rgba(22, 16, 87, 0.08) !important;
  border-top-left-radius: 15px !important;
  border-top-right-radius: 15px !important;
}

.section-number {
  width: 32px !important;
  height: 32px !important;
  border-radius: 50% !important;
  display: flex !important;
  align-items: center !important;
  justify-content: center !important;
  font-family: 'Fraunces', serif !important;
  font-weight: 700 !important;
  font-size: 0.9rem !important;
  background: #EDE9FE !important;
  color: #6D28D9 !important;
  border: 1.5px solid #C4B5FD !important;
  flex-shrink: 0 !important;
}

.section-card:nth-of-type(2) .section-number {
  background: #CCFBF1 !important;
  color: #0F766E !important;
  border-color: #5EEAD4 !important;
}

.section-title {
  font-family: 'Fraunces', serif !important;
  font-weight: 700 !important;
  font-size: 1.15rem !important;
  color: #161057 !important;
  margin: 0 !important;
  letter-spacing: -0.01em !important;
}

.fields-grid {
  padding: 1.5rem 1.75rem 1.75rem !important;
  gap: 1.25rem !important;
}

.field-label {
  font-size: 0.85rem !important;
  font-weight: 700 !important;
  color: #161057 !important;
  margin-bottom: 0.4rem !important;
}

.field-input {
  border: 1.5px solid #E2E8F0 !important;
  border-radius: 10px !important;
  padding: 0.75rem 1rem !important;
  font-size: 0.92rem !important;
  background: #FFFFFF !important;
  color: #1E293B !important;
  transition: all 0.2s ease !important;
}

.field-input:focus {
  border-color: #04907C !important;
  box-shadow: 0 0 0 3px rgba(4, 144, 124, 0.14) !important;
  outline: none !important;
}

/* Radio Option Cards in Demographics */
.radio-grid {
  gap: 0.85rem !important;
}

.radio-option {
  border: 1.5px solid #E2E8F0 !important;
  border-radius: 12px !important;
  padding: 0.85rem 1.15rem !important;
  background: #FFFFFF !important;
  transition: all 0.2s ease !important;
  cursor: pointer !important;
  display: flex !important;
  align-items: center !important;
  gap: 10px !important;
}

.radio-option:hover {
  border-color: #5EEAD4 !important;
  background: #F0FDFA !important;
}

.radio-option.radio-selected {
  border-color: #161057 !important;
  background: #FAF8FF !important;
  color: #161057 !important;
  font-weight: 600 !important;
  box-shadow: 0 2px 8px rgba(22, 16, 87, 0.06) !important;
}

/* Question Blocks (Step 4+) */
.questions-list {
  display: flex !important;
  flex-direction: column !important;
  gap: 1.25rem !important;
}

.q-block {
  background: #FFFFFF !important;
  border: 1.5px solid rgba(22, 16, 87, 0.08) !important;
  border-radius: 16px !important;
  padding: 1.5rem clamp(1.25rem, 3vw, 2.25rem) !important;
  margin-bottom: 0 !important;
  transition: all 0.2s ease !important;
  box-shadow: 0 2px 8px rgba(22, 16, 87, 0.03) !important;
}

.q-block:hover {
  border-color: rgba(22, 16, 87, 0.18) !important;
  box-shadow: 0 5px 16px rgba(22, 16, 87, 0.06) !important;
}

.q-header-row {
  display: flex !important;
  align-items: center !important;
  gap: 0.65rem !important;
  margin-bottom: 0.65rem !important;
}

.q-number {
  background: #EDE9FE !important;
  color: #6D28D9 !important;
  border: 1.5px solid #C4B5FD !important;
  font-family: 'Fraunces', serif !important;
  font-size: 0.72rem !important;
  font-weight: 700 !important;
  padding: 0.22rem 0.65rem !important;
  border-radius: 99px !important;
  letter-spacing: 0.04em !important;
}

.q-short {
  font-size: 0.75rem !important;
  font-weight: 700 !important;
  text-transform: uppercase !important;
  letter-spacing: 0.06em !important;
  color: #64748B !important;
  font-family: var(--font-body) !important;
}

.q-text {
  font-size: 0.96rem !important;
  font-weight: 500 !important;
  color: #1E293B !important;
  line-height: 1.55 !important;
  margin-bottom: 1rem !important;
}

/* Likert Option Buttons */
.options {
  display: flex !important;
  gap: 0.65rem !important;
  flex-wrap: wrap !important;
}

.opt-btn {
  border: 1.5px solid #E2E8F0 !important;
  border-radius: 10px !important;
  padding: 0.65rem 1.25rem !important;
  font-size: 0.88rem !important;
  font-weight: 600 !important;
  color: #1E293B !important;
  background: #FFFFFF !important;
  min-height: 44px !important;
  transition: all 0.18s ease !important;
  cursor: pointer !important;
  display: inline-flex !important;
  align-items: center !important;
  justify-content: center !important;
  box-shadow: 0 1px 2px rgba(0, 0, 0, 0.03) !important;
}

.opt-btn:hover {
  border-color: #04907C !important;
  background: #F0FDFA !important;
  color: #0F766E !important;
  transform: translateY(-1px) !important;
}

.opt-btn.selected {
  background: #161057 !important;
  border-color: #161057 !important;
  color: #FFFFFF !important;
  font-weight: 700 !important;
  box-shadow: 0 4px 14px rgba(22, 16, 87, 0.2) !important;
  transform: translateY(-1px) !important;
}

.opt-btn:focus-visible {
  outline: 3px solid #04907C !important;
  outline-offset: 2px !important;
}

.radio-indicator {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  margin-right: 0.4rem;
  font-size: 0.82rem;
  font-weight: 800;
  line-height: 1;
}

.q-helper-liner {
  font-size: 0.8125rem;
  color: #475569;
  background: #F1F5F9;
  border-left: 3px solid #04907C;
  padding: 0.5rem 0.85rem;
  border-radius: 6px;
  margin: -0.25rem 0 0.75rem;
  line-height: 1.45;
}

.dimension-comment-block {
  margin-top: 1.75rem;
  padding: 1.25rem 1.5rem;
  background: #F8FAFC;
  border: 1px dashed #CBD5E1;
  border-radius: 12px;
}

.dimension-comment-label {
  display: block;
  font-size: 0.88rem;
  font-weight: 600;
  color: #1E293B;
  margin-bottom: 0.25rem;
}

.dimension-comment-label .optional-tag {
  font-weight: 400;
  color: #64748B;
  font-size: 0.8rem;
}

.dimension-comment-hint {
  font-size: 0.78rem;
  color: #64748B;
  margin: 0 0 0.65rem;
  line-height: 1.4;
}

.dimension-comment-textarea {
  width: 100%;
  border: 1.5px solid #CBD5E1;
  border-radius: 8px;
  padding: 0.65rem 0.85rem;
  font-family: inherit;
  font-size: 0.85rem;
  color: #1E293B;
  background: #FFFFFF;
  resize: vertical;
  min-height: 72px;
  box-sizing: border-box;
  transition: border-color 0.15s ease, box-shadow 0.15s ease;
}

.dimension-comment-textarea:focus {
  outline: none;
  border-color: #04907C;
  box-shadow: 0 0 0 3px rgba(4, 144, 124, 0.15);
}

.dimension-comment-char-count {
  text-align: right;
  font-size: 0.72rem;
  color: #94A3B8;
  margin-top: 0.35rem;
}

/* Gating Question Callout Block */
.gating-block {
  background: #FFFDF5 !important;
  border: 1.5px solid #FDE68A !important;
  border-radius: 16px !important;
  padding: 1.5rem clamp(1.25rem, 3vw, 2.25rem) !important;
}

.gating-eligibility-label {
  display: inline-block !important;
  font-size: 0.6875rem !important;
  font-weight: 700 !important;
  padding: 0.22rem 0.65rem !important;
  border-radius: 99px !important;
  letter-spacing: 0.06em !important;
  text-transform: uppercase !important;
  background: #FEF3C7 !important;
  color: #B45309 !important;
  margin-bottom: 0.5rem !important;
}

/* =========================================================
   DOCKED APPLICATION BOTTOM NAVIGATION FOOTER
   ========================================================= */
.app-docked-footer {
  flex-shrink: 0 !important;
  width: 100% !important;
  background: #FFFFFF !important;
  border-top: 1px solid rgba(22, 16, 87, 0.09) !important;
  box-shadow: 0 -4px 16px rgba(22, 16, 87, 0.04) !important;
  z-index: 100 !important;
  padding: 0.85rem 0 !important;
  padding-bottom: max(0.85rem, env(safe-area-inset-bottom, 0.85rem)) !important;
  box-sizing: border-box !important;
}

.docked-footer-inner {
  max-width: 1240px !important;
  margin: 0 auto !important;
  padding: 0 clamp(1rem, 3.5vw, 3rem) !important;
  display: flex !important;
  justify-content: space-between !important;
  align-items: center !important;
  width: 100% !important;
  box-sizing: border-box !important;
  gap: 1rem !important;
}

.docked-footer-inner > :first-child {
  flex: 0 0 auto !important;
}

.docked-footer-inner .step-nav-mid {
  display: flex !important;
  justify-content: center !important;
  align-items: center !important;
  flex: 1 1 auto !important;
}

.docked-footer-inner .step-nav-mid:empty {
  display: none !important;
}

.docked-footer-inner > :last-child {
  flex: 0 0 auto !important;
  margin-left: auto !important;
}

.btn-next-compact {
  background: #161057 !important;
  color: #FFFFFF !important;
  border: none !important;
  border-radius: 99px !important;
  padding: 0.65rem 1.75rem !important;
  font-size: 0.925rem !important;
  font-weight: 700 !important;
  box-shadow: 0 4px 12px rgba(22, 16, 87, 0.18) !important;
  transition: all 0.2s ease !important;
  cursor: pointer !important;
  white-space: nowrap !important;
  display: inline-flex !important;
  align-items: center !important;
  justify-content: center !important;
  min-height: 42px !important;
  box-sizing: border-box !important;
}

.btn-next-compact:hover {
  background: #0D0A35 !important;
  transform: translateY(-1px) !important;
  box-shadow: 0 6px 16px rgba(22, 16, 87, 0.25) !important;
}

.btn-back-compact {
  background: #F8FAFC !important;
  border: 1.5px solid #CBD5E1 !important;
  color: #334155 !important;
  border-radius: 99px !important;
  padding: 0.65rem 1.4rem !important;
  font-weight: 600 !important;
  font-size: 0.925rem !important;
  transition: all 0.2s ease !important;
  cursor: pointer !important;
  white-space: nowrap !important;
  display: inline-flex !important;
  align-items: center !important;
  justify-content: center !important;
  min-height: 42px !important;
  box-sizing: border-box !important;
}

.btn-back-compact:hover {
  border-color: #94A3B8 !important;
  background: #F1F5F9 !important;
  color: #0F172A !important;
}

.btn-submit {
  background: linear-gradient(135deg, #04907C 0%, #037A69 100%) !important;
  color: #FFFFFF !important;
  border: none !important;
  border-radius: 99px !important;
  padding: 0.65rem 2rem !important;
  font-weight: 700 !important;
  font-size: 0.95rem !important;
  box-shadow: 0 4px 16px rgba(4, 144, 124, 0.3) !important;
  transition: all 0.2s ease !important;
  cursor: pointer !important;
  white-space: nowrap !important;
  display: inline-flex !important;
  align-items: center !important;
  justify-content: center !important;
  min-height: 42px !important;
  box-sizing: border-box !important;
}

.btn-submit:hover:not(:disabled) {
  transform: translateY(-1px) !important;
  box-shadow: 0 6px 20px rgba(4, 144, 124, 0.4) !important;
}

.btn-submit:disabled {
  opacity: 0.6 !important;
  cursor: not-allowed !important;
}

.btn-start-fresh {
  background: transparent !important;
  border: 1px dashed rgba(22, 16, 87, 0.25) !important;
  color: #64748B !important;
  border-radius: 8px !important;
  padding: 0.5rem 0.9rem !important;
  font-weight: 600 !important;
  font-size: 0.85rem !important;
  cursor: pointer !important;
  transition: all 0.2s ease !important;
  white-space: nowrap !important;
}

.btn-start-fresh:hover {
  color: #161057 !important;
  background: rgba(22, 16, 87, 0.04) !important;
  border-style: solid !important;
}

/* =========================================================
   RESPONSIVE MOBILE NAVIGATION (max-width: 640px)
   ========================================================= */
@media (max-width: 640px) {
  .inline-nav-bar {
    display: grid !important;
    grid-template-columns: 1fr 1fr !important;
    grid-template-areas:
      "back next"
      "mid  mid" !important;
    align-items: center !important;
    gap: 0.75rem !important;
    padding: 1rem 0 0.5rem !important;
    margin-top: 1rem !important;
    width: 100% !important;
  }

  .inline-nav-bar > :first-child {
    grid-area: back !important;
    width: 100% !important;
    display: flex !important;
  }

  .inline-nav-bar > :last-child {
    grid-area: next !important;
    width: 100% !important;
    display: flex !important;
    margin-left: 0 !important;
  }

  .inline-nav-bar .step-nav-mid {
    grid-area: mid !important;
    width: 100% !important;
    display: flex !important;
    justify-content: center !important;
    align-items: center !important;
    margin-top: 0.15rem !important;
  }

  .inline-nav-bar .step-nav-mid:empty {
    display: none !important;
  }

  .inline-nav-bar .btn-back-compact,
  .inline-nav-bar .btn-next-compact,
  .inline-nav-bar .btn-submit {
    width: 100% !important;
    min-height: 46px !important;
    padding: 0.65rem 0.75rem !important;
    font-size: 0.9rem !important;
    border-radius: 12px !important;
    justify-content: center !important;
    text-align: center !important;
    white-space: nowrap !important;
    box-sizing: border-box !important;
  }

  .inline-nav-bar .step-nav-mid .save-continue-container {
    display: inline-flex !important;
  }

  .inline-nav-bar .step-nav-mid .save-continue-container :deep(.btn-save-draft) {
    min-height: 38px !important;
    padding: 0.45rem 0.9rem !important;
    font-size: 0.8rem !important;
    border-radius: 8px !important;
  }

  .inline-nav-bar .btn-start-fresh {
    min-height: 38px !important;
    padding: 0.45rem 1rem !important;
    font-size: 0.8rem !important;
    border-radius: 8px !important;
  }

  .scroll-bottom-clearance {
    display: none !important;
    height: 0 !important;
  }
}

@media (max-width: 380px) {
  .inline-nav-bar {
    padding: 1rem 0 0.75rem !important;
    gap: 0.5rem !important;
  }
  .inline-nav-bar .btn-back-compact,
  .inline-nav-bar .btn-next-compact,
  .inline-nav-bar .btn-submit {
    font-size: 0.825rem !important;
    padding: 0.55rem 0.4rem !important;
  }
}

.submit-error-banner {
  background: #FEE2E2 !important;
  color: #DC2626 !important;
  border: 1px solid #FCA5A5 !important;
  border-radius: 10px !important;
  padding: 0.85rem 1.25rem !important;
  font-size: 0.9rem !important;
  font-weight: 600 !important;
  margin-top: 1rem !important;
  text-align: center !important;
}


/* =========================================================
   METHOD A — ORGANISATION TEXT INPUT VALIDATION
   ========================================================= */

.org-input-wrapper {
  position: relative;
  display: flex;
  align-items: center;
}

.validation-spinner {
  position: absolute;
  right: 12px;
  top: 50%;
  transform: translateY(-50%);
  width: 18px;
  height: 18px;
  border: 2px solid #E5E7EB;
  border-top-color: var(--c-accent);
  border-radius: 50%;
  animation: spin 0.8s linear infinite;
}

.field-input.input-success {
  border-color: #10B981;
  background: rgba(16, 185, 129, 0.02);
}

.field-input.input-success:focus {
  border-color: #10B981;
  box-shadow: 0 0 0 3px rgba(16, 185, 129, 0.1);
}

.success-message {
  display: block;
  font-size: 0.875rem;
  color: #10B981;
  margin-top: 0.5rem;
  font-weight: 500;
}

.success-message::before {
  content: '✓ ';
  font-weight: 700;
}

@keyframes spin {
  0% { transform: translateY(-50%) rotate(0deg); }
  100% { transform: translateY(-50%) rotate(360deg); }
}

</style>
