export function PrepCard({ name, role, company, tags = [], href, locked = false }) {
  return (
    <a href={href} className="ps-card">
      <div className="ps-card-head">
        <div className="ps-card-avatar" aria-hidden="true">
          {name.charAt(0).toUpperCase()}
        </div>

        {locked && (
          <span className="ps-card-lock">
            <span aria-hidden="true">🔐</span>
            Protected
          </span>
        )}
      </div>

      <div className="ps-card-name">{name}</div>
      <div className="ps-card-role">{role}</div>
      <div className="ps-card-company">{company}</div>

      <div className="ps-card-divider" />

      <div className="ps-card-tags">
        {tags.map((tag) => (
          <span key={tag} className="ps-card-tag">
            {tag}
          </span>
        ))}
      </div>

      <div className="ps-card-arrow" aria-hidden="true">
        <svg width="12" height="12" viewBox="0 0 24 24" fill="none">
          <path d="M7 17L17 7M17 7H7M17 7v10" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" />
        </svg>
      </div>
    </a>
  )
}
