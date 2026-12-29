export function PrepCard({ name, role, company, tags = [], href, locked = false, featured = false }) {
  return (
    <a href={href} className={`ub-card${featured ? ' dark' : ''}`}>
      <div className="ub-card-head">
        <div className="ub-card-avatar" aria-hidden="true">
          {name.charAt(0).toUpperCase()}
        </div>

        {locked && (
          <span className="ub-card-lock">
            <svg width="12" height="12" viewBox="0 0 24 24" fill="none" aria-hidden="true">
              <rect x="4" y="11" width="16" height="10" rx="2" stroke="currentColor" strokeWidth="2" />
              <path d="M8 11V7a4 4 0 0 1 8 0v4" stroke="currentColor" strokeWidth="2" strokeLinecap="round" />
            </svg>
            Protected
          </span>
        )}
      </div>

      <div className="ub-card-name">{name}</div>
      <div className="ub-card-role">{role}</div>
      <div className="ub-card-company">{company}</div>

      <div className="ub-card-tags">
        {tags.map((tag) => (
          <span key={tag} className="ub-card-tag">
            {tag}
          </span>
        ))}
      </div>

      <div className="ub-card-foot">
        <span className="ub-card-cta">Open guide</span>
        <span className="ub-card-arrow" aria-hidden="true">
          <svg width="14" height="14" viewBox="0 0 24 24" fill="none">
            <path d="M7 17L17 7M17 7H7M17 7v10" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" />
          </svg>
        </span>
      </div>
    </a>
  )
}
