export function SiteFooter() {
  return (
    <div className="ub-footer">
      <div className="ub-footer-top">
        <div>
          <div className="ub-footer-wordmark">PrepSuite</div>
          <p className="ub-footer-tagline">
            Structured interview preparation guides, engineered for real outcomes.
          </p>
        </div>

        <span className="ub-footer-pill">
          Private candidate access
        </span>
      </div>

      <div className="ub-footer-bottom">
        <span>© {new Date().getFullYear()} PrepSuite. Protected material.</span>
        <span>Light &amp; Dark mode · Powered by agents-maker</span>
      </div>
    </div>
  )
}
