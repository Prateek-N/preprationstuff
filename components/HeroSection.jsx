export function HeroSection() {
  return (
    <section className="ub-hero">
      <div>
        <p className="ub-eyebrow">Interview preparation portal</p>
        <h1 className="ub-hero-title">
          Your interview,<br />engineered.
        </h1>
        <p className="ub-hero-sub">
          Role-tailored Q&amp;As, financial frameworks, and resume defense dossiers — built in a focused black-and-white workspace.
        </p>

        <div className="ub-hero-actions">
          <a href="/docs/keerthi-musunuru-nsg-prep" className="ub-btn ub-btn-primary">
            Open live guide
          </a>
          <a href="#active-guide" className="ub-btn ub-btn-subtle">
            View overview
          </a>
        </div>

        <div className="ub-chip-row">
          <span className="ub-chip">1 active guide</span>
          <span className="ub-chip">20 verified Q&amp;As</span>
          <span className="ub-chip">Password protected</span>
        </div>
      </div>

      <div className="ub-request-card" aria-label="Live guide summary">
        <div className="ub-request-tabs" role="tablist">
          <span className="ub-request-tab active">Live</span>
          <span className="ub-request-tab">Locked</span>
        </div>

        <div className="ub-request-row">
          <span className="ub-request-dot" aria-hidden="true" />
          <div className="ub-request-meta">
            <span className="ub-request-label">Candidate</span>
            <span className="ub-request-val">Keerthi Musunuru</span>
          </div>
        </div>

        <div className="ub-request-row">
          <span className="ub-request-dot square" aria-hidden="true" />
          <div className="ub-request-meta">
            <span className="ub-request-label">Target role</span>
            <span className="ub-request-val">Business Operations Analyst — LDP</span>
          </div>
        </div>

        <div className="ub-request-row">
          <span className="ub-request-dot square" aria-hidden="true" />
          <div className="ub-request-meta">
            <span className="ub-request-label">Company</span>
            <span className="ub-request-val">Noor Staffing Group · NYC</span>
          </div>
        </div>

        <div className="ub-request-cta">
          <a href="/docs/keerthi-musunuru-nsg-prep" className="ub-btn ub-btn-primary ub-btn-full">
            Unlock preparation guide
          </a>
        </div>
      </div>
    </section>
  )
}
