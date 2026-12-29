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
      }, 420)
    } else {
      setError('Incorrect access key. Please try again.')
      setShaking(true)
      timerRef.current = setTimeout(() => setShaking(false), 420)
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
      <div className="ub-gate-loading">
        <div className="ub-gate-spinner" aria-hidden="true" />
        Loading preparation guide...
      </div>
    )
  }

  if (!unlocked) {
    return (
      <div className="ub-gate-wrap">
        <div className={`ub-gate-card${unlocking ? ' unlocking' : ''}`}>
          <div className="ub-gate-icon" aria-hidden="true">
            <svg width="22" height="22" viewBox="0 0 24 24" fill="none">
              <rect x="4" y="11" width="16" height="10" rx="2" stroke="currentColor" strokeWidth="2" />
              <path d="M8 11V7a4 4 0 0 1 8 0v4" stroke="currentColor" strokeWidth="2" strokeLinecap="round" />
            </svg>
          </div>

          <h2 className="ub-gate-title">Protected guide</h2>
          <p className="ub-gate-desc">
            Enter the access key for <strong>{resolvedName}</strong> to unlock this preparation suite.
          </p>

          <form onSubmit={handleUnlock} className="ub-gate-form">
            <div className={`ub-gate-input-wrap${shaking ? ' shaking' : ''}`}>
              <input
                className={`ub-gate-input${error ? ' error' : ''}`}
                type={showPassword ? 'text' : 'password'}
                placeholder="Access key"
                value={inputVal}
                onChange={(e) => {
                  setInputVal(e.target.value)
                  if (error) setError('')
                }}
                autoFocus
              />
              <button
                type="button"
                className="ub-gate-toggle"
                onClick={() => setShowPassword(!showPassword)}
                aria-label={showPassword ? 'Hide password' : 'Show password'}
              >
                {showPassword ? 'Hide' : 'Show'}
              </button>
            </div>

            {error && (
              <div className="ub-gate-error" role="alert">
                {error}
              </div>
            )}

            <button className="ub-btn ub-btn-primary ub-btn-full" type="submit">
              {unlocking ? 'Unlocking...' : 'Continue'}
            </button>
          </form>

          <div className="ub-gate-foot">
            Private candidate preparation · PrepSuite
          </div>
        </div>
      </div>
    )
  }

  return (
    <div className="ub-unlocked">
      <div className="ub-gate-lockbar">
        <button type="button" onClick={handleLock} className="ub-gate-lockbtn">
          <svg width="12" height="12" viewBox="0 0 24 24" fill="none" aria-hidden="true">
            <rect x="4" y="11" width="16" height="10" rx="2" stroke="currentColor" strokeWidth="2" />
            <path d="M8 11V7a4 4 0 0 1 8 0v4" stroke="currentColor" strokeWidth="2" strokeLinecap="round" />
          </svg>
          Lock guide
        </button>
      </div>
      {children}
    </div>
  )
}
