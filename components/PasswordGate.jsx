'use client'

import React, { useState, useEffect, useRef } from 'react'
import { usePathname } from 'next/navigation'

const SLUG_TO_CANDIDATE = {
  'keerthi-musunuru-nsg-prep': 'Keerthi Musunuru',
  'mohammed-ibrahim-amazon-dc-prep': 'Mohammed Ibrahim',
  'fikerete-schwab-dba-prep': 'Fikerete Semma',
  'venkata-fde-health-prep': 'Venkata Sai Varun Munagavalasa',
  'bibek-yale-reporting-prep': 'Bibek Thapa',
  'aaditi-amex-ba-prep': 'Aaditi Roy',
  'varun-gdit-aiml-prep': 'Varun Sambath Kumar',
  'fikerete-semma-sql-dba-prep': 'Fikerete Semma',
  'pavan-edyou-prep': 'Pavan Chandramouleswara',
  'priyanka-gantam-walmart-prep': 'Priyanka Gantam',
  'sandeep-kasiraju-indegene-prep': 'Sandeep Kasiraju',
  'ashutosh-amazon-live-events-prep': 'Ashutosh Rudraksh',
  'ashutosh-mercor-applied-ai-prep': 'Ashutosh Rudraksh',
  'ashutosh-oscar-health-prep': 'Ashutosh Rudraksh',
  'asha-alignment-health-prep': 'Asha',
  'teja-purpose-financial-prep': 'Teja',
  'teja-walmart-transportation-prep': 'Teja',
  'nikitha-ramesh-tpm-prep': 'Nikitha Ramesh',
  'zainab-asif-syntax-ai-prep': 'Zainab Asif',
  'ashutosh-oscar-prep': 'Ashutosh Rudraksh',
  'karthik-adsgency-ai-prep': 'Karthik Ravula',
  'kiranmai-amazon-sde-prep': 'Venkata Satya Kiranmai Challagulla',
  'karthik-kalyan-fullstack-prep': 'Karthik Kalyan Kakumanu',
  'lakshmi-hitachi-vantara-prep': 'Lakshmi',
  'lakshmi-pranitha-wise-prep': 'Lakshmi Pranitha',
  'rujuwal-garg-resume-deepdive': 'Rujuwal Garg',
  'janaki-qa-automation-14day-prep': 'Janaki Ashok Kumar',
  'janaki-oracle-prep': 'Janaki Ashok Kumar',
  'pavan-fal-senior-data-engineer-prep': 'Pavan Chandramouleswara',
  'pavan-chandramouleswara-data-engineer-prep': 'Pavan Chandramouleswara',
  'lawrence-cybersecurity-analyst-prep': 'Lawrence Doh',
  'ashish-fedex-data-scientist-prep': 'Sai Ashish Chavali',
  'charan-amazon-sysde-prep': 'Charan Kumar Kundavarapu',
  'pranavi-rooms-to-go-prep': 'Pranavi Myneni',
  'suvishal-operations-analyst-prep': 'Suvishal Kalakoti',
  'aryan-bigcommerce-prep': 'Aryan Agrawal',
  'dhwani-eq-bank-prep': 'Dhwani Vora',
  'dhwani-vora-uline-prep': 'Dhwani Vora',
  'sampath-cid-prep': 'Sampath Thota',
  'vijaya-fintech-ops-prep': 'Vijaya Krishna Ande',
  'pratik-hanchate-amplitude-prep': 'Pratik Hanchate',
  'sirisha-genai-prep': 'Sirisha Nelapudi',
  'sirisha-genai-new-prep': 'Sirisha Nelapudi',
  'dineesha-support-prep': 'Dineesha',
  'ali-shan-integra-prep': 'Ali Shan',
  'sai-mallesh-aws-prep': 'Sai Mallesh',
  'sai-charan-caterpillar-prep': 'Sai Charan',
  'venkata-chaitanya-aws-glue-prep': 'Venkata Chaitanya',
  'venkata-chaitanya-citi-prep': 'Venkata Chaitanya',
  'haritha-anand-bcg-prep': 'Haritha Anand',
  'haritha-amazon-wwde-prep': 'Haritha',
  'vaishnavi-torc-mcu-applications-prep': 'Vaishnavi',
  'harnish-frontend-backend-coding-prep': 'Harnish Savadia',
}

const PASSWORD_TO_CANDIDATE = {
  keerthi: 'Keerthi Musunuru',
  ibrahim: 'Mohammed Ibrahim',
  venkata: 'Venkata Sai Varun Munagavalasa',
  bibek: 'Bibek Thapa',
  aaditi: 'Aaditi Roy',
  varun: 'Varun Sambath Kumar',
  fikerete: 'Fikerete Semma',
  pavanedyou: 'Pavan Chandramouleswara',
  priyanka: 'Priyanka Gantam',
  sandeep: 'Sandeep Kasiraju',
  haritha: 'Haritha',
  asha: 'Asha',
  teja: 'Teja',
  nikitha: 'Nikitha Ramesh',
  zainab: 'Zainab Asif',
  suvishal: 'Suvishal Kalakoti',
  ashutosh: 'Ashutosh Rudraksh',
  mercor: 'Ashutosh Rudraksh',
  kiranmai: 'Venkata Satya Kiranmai Challagulla',
  karthik: 'Karthik Kalyan Kakumanu',
  lakshmi: 'Lakshmi Pranitha',
  rg: 'Rujuwal Garg',
  janaki: 'Janaki Ashok Kumar',
  pavan: 'Pavan Chandramouleswara',
  lawrence: 'Lawrence Doh',
  ashish: 'Sai Ashish Chavali',
  charan: 'Charan Kumar Kundavarapu',
  pranavi: 'Pranavi Myneni',
  aryan: 'Aryan Agrawal',
  dhwani: 'Dhwani Vora',
  sampath: 'Sampath Thota',
  vijaya: 'Vijaya Krishna Ande',
}

export function PasswordGate({ password = 'Access', candidateName, name, children }) {
  const pathname = usePathname() || ''
  const slug = pathname.replace(/^\/docs\//, '').replace(/\/$/, '').toLowerCase()

  const resolvedName =
    candidateName ||
    name ||
    SLUG_TO_CANDIDATE[slug] ||
    (password && PASSWORD_TO_CANDIDATE[password.toLowerCase()]) ||
    'Candidate'

  const [unlocked, setUnlocked] = useState(false)
  const [inputVal, setInputVal] = useState('')
  const [error, setError] = useState('')
  const [showPassword, setShowPassword] = useState(false)
  const [mounted, setMounted] = useState(false)
  const [shaking, setShaking] = useState(false)
  const [unlocking, setUnlocking] = useState(false)
  const timerRef = useRef(null)

  const storageKey = `auth_gate_${password.toLowerCase()}`

  useEffect(() => {
    setMounted(true)
    const storedAuth = typeof window !== 'undefined' ? sessionStorage.getItem(storageKey) : null
    if (storedAuth === 'true') setUnlocked(true)
    return () => {
      if (timerRef.current) clearTimeout(timerRef.current)
    }
  }, [storageKey])

  const handleUnlock = (e) => {
    if (e) e.preventDefault()
    if (inputVal.trim() === password) {
      setUnlocking(true)
      timerRef.current = setTimeout(() => {
        setUnlocked(true)
        setError('')
        if (typeof window !== 'undefined') sessionStorage.setItem(storageKey, 'true')
      }, 480)
    } else {
      setError('Incorrect password. Please try again.')
      setShaking(true)
      timerRef.current = setTimeout(() => setShaking(false), 500)
    }
  }

  const handleLock = () => {
    setUnlocked(false)
    setInputVal('')
    setError('')
    setUnlocking(false)
    if (typeof window !== 'undefined') sessionStorage.removeItem(storageKey)
  }

  if (!mounted) {
    return (
      <div className="ps-gate-loading">
        <div className="ps-gate-spinner" aria-hidden="true" />
        Loading preparation guide...
      </div>
    )
  }

  if (!unlocked) {
    return (
      <div className="ps-gate-wrap">
        <div className={`ps-gate-card${unlocking ? ' unlocking' : ''}`}>
          <div className="ps-gate-topline" aria-hidden="true" />

          <div className="ps-gate-icon-wrap" aria-hidden="true">
            <div className="ps-gate-icon-ring" />
            <div className="ps-gate-icon">
              <svg width="30" height="30" viewBox="0 0 24 24" fill="none">
                <rect x="3" y="11" width="18" height="11" rx="2.5" stroke="var(--accent-blue)" strokeWidth="1.6" />
                <path d="M7 11V7a5 5 0 0110 0v4" stroke="var(--accent-violet)" strokeWidth="1.6" strokeLinecap="round" />
                <circle cx="12" cy="16" r="1.5" fill="var(--accent-blue)" />
                <line x1="12" y1="17.5" x2="12" y2="19.5" stroke="var(--accent-blue)" strokeWidth="1.6" strokeLinecap="round" />
              </svg>
            </div>
          </div>

          <h2 className="ps-gate-title">Protected Guide</h2>
          <p className="ps-gate-desc">
            This material for <strong>{resolvedName}</strong> is password-protected.
            Enter your access key to continue.
          </p>

          <form onSubmit={handleUnlock} className="ps-gate-form">
            <div className={`ps-gate-input-wrap${shaking ? ' shaking' : ''}`}>
              <input
                className={`ps-gate-input${error ? ' error' : ''}`}
                type={showPassword ? 'text' : 'password'}
                placeholder="Enter access password..."
                value={inputVal}
                onChange={(e) => {
                  setInputVal(e.target.value)
                  if (error) setError('')
                }}
                autoFocus
                style={{ letterSpacing: showPassword ? 'normal' : '0.08em' }}
              />
              <button
                type="button"
                className="ps-gate-toggle"
                onClick={() => setShowPassword(!showPassword)}
                aria-label={showPassword ? 'Hide password' : 'Show password'}
              >
                {showPassword ? 'Hide' : 'Show'}
              </button>
            </div>

            {error && (
              <div className="ps-gate-error" role="alert">
                <svg width="14" height="14" viewBox="0 0 24 24" fill="none" aria-hidden="true">
                  <circle cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="1.6" />
                  <line x1="12" y1="8" x2="12" y2="12" stroke="currentColor" strokeWidth="1.6" strokeLinecap="round" />
                  <circle cx="12" cy="16" r="1" fill="currentColor" />
                </svg>
                {error}
              </div>
            )}

            <button className="ps-gate-submit" type="submit">
              {unlocking ? (
                <>
                  <span className="ps-gate-spinner" style={{ width: 15, height: 15, margin: 0, borderColor: 'rgba(255,255,255,0.35)', borderTopColor: '#fff' }} />
                  Unlocking...
                </>
              ) : (
                <>
                  <svg width="15" height="15" viewBox="0 0 24 24" fill="none" aria-hidden="true">
                    <path d="M12 2L3 7v5c0 5.25 3.75 10.15 9 11.35C17.25 22.15 21 17.25 21 12V7L12 2Z" fill="white" fillOpacity="0.88" />
                    <path d="M9 12l2 2 4-4" stroke="white" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" />
                  </svg>
                  Unlock Preparation Guide
                </>
              )}
            </button>
          </form>

          <div className="ps-gate-foot">
            <svg width="11" height="11" viewBox="0 0 24 24" fill="none" aria-hidden="true">
              <rect x="3" y="11" width="18" height="11" rx="2" stroke="currentColor" strokeWidth="1.5" />
              <path d="M7 11V7a5 5 0 0110 0v4" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" />
            </svg>
            Protected candidate preparation suite · PrepSuite
          </div>
        </div>
      </div>
    )
  }

  return (
    <div className="ps-unlocked">
      <div className="ps-gate-lockbar">
        <button type="button" onClick={handleLock} className="ps-gate-lockbtn">
          <svg width="12" height="12" viewBox="0 0 24 24" fill="none" aria-hidden="true">
            <rect x="3" y="11" width="18" height="11" rx="2" stroke="currentColor" strokeWidth="1.6" />
            <path d="M7 11V7a5 5 0 0110 0v4" stroke="currentColor" strokeWidth="1.6" strokeLinecap="round" />
          </svg>
          Lock Guide
        </button>
      </div>
      {children}
    </div>
  )
}
