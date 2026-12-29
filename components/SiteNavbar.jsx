export function SiteNavbar() {
  return (
    <div className="ps-nav-brand">
      <div className="ps-nav-logo" aria-hidden="true">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
          <path d="M12 2L3 7v5c0 5.25 3.75 10.15 9 11.35C17.25 22.15 21 17.25 21 12V7L12 2Z" fill="white" fillOpacity="0.92" />
          <path d="M9 12l2 2 4-4" stroke="white" strokeWidth="1.9" strokeLinecap="round" strokeLinejoin="round" />
        </svg>
      </div>
      <span className="ps-nav-wordmark">PrepSuite</span>
      <span className="ps-nav-badge">Portal</span>
    </div>
  )
}
