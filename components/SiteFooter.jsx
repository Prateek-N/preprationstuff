export function SiteFooter() {
  return (
    <div className="ps-footer">
      <div className="ps-footer-top">
        <div className="ps-footer-brand">
          <div className="ps-footer-brand-row">
            <div className="ps-footer-logo" aria-hidden="true">
              <svg width="13" height="13" viewBox="0 0 24 24" fill="none">
                <path d="M12 2L3 7v5c0 5.25 3.75 10.15 9 11.35C17.25 22.15 21 17.25 21 12V7L12 2Z" fill="white" fillOpacity="0.92" />
                <path d="M9 12l2 2 4-4" stroke="white" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" />
              </svg>
            </div>
            <span className="ps-footer-wordmark">PrepSuite</span>
          </div>
          <p className="ps-footer-tagline">
            Interview preparation — engineered for outcomes.
          </p>
        </div>

        <div className="ps-footer-pill">
          <svg width="14" height="14" viewBox="0 0 24 24" fill="none" aria-hidden="true">
            <circle cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="1.5" />
            <path d="M12 6v6l4 2" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" />
          </svg>
          <span>
            Structured by <strong>agents-maker</strong>
          </span>
        </div>
      </div>

      <div className="ps-footer-bottom">
        <span>© {new Date().getFullYear()} PrepSuite. Protected material.</span>
        <span>Light &amp; Dark mode · Private access only</span>
      </div>
    </div>
  )
}
