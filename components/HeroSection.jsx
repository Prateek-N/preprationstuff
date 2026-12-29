export function HeroSection() {
  const highlights = [
    { icon: '🔐', label: 'Protected Candidate Access' },
    { icon: '🎯', label: 'Role-Tailored Deep Dives' },
    { icon: '💬', label: 'First-Person Q&A Library' },
    { icon: '🌗', label: 'Light & Dark Mode' }
  ]

  return (
    <section className="ps-hero">
      <div className="ps-hero-orb-1" aria-hidden="true" />
      <div className="ps-hero-orb-2" aria-hidden="true" />

      <div className="ps-hero-badge">
        <span className="ps-hero-dot" aria-hidden="true" />
        Powered by agents-maker
      </div>

      <h1 className="ps-hero-title">
        Your Interview,<br />Engineered.
      </h1>

      <p className="ps-hero-sub">
        Structured preparation guides for high-stakes interviews.
        Every Q&amp;A, framework, and resume defense — built to land the offer.
      </p>

      <div className="ps-hero-stats">
        {highlights.map((stat) => (
          <div key={stat.label} className="ps-hero-pill">
            <span aria-hidden="true">{stat.icon}</span>
            <span>{stat.label}</span>
          </div>
        ))}
      </div>
    </section>
  )
}
