import React from 'react'
import { Link } from 'react-router-dom'

export const Landing: React.FC = () => {
  return (
    <section>
      <h1>Welcome to Hanuman School</h1>
      <p>Bangalore · Inspiring academic excellence and values.</p>

      <div className="cards">
        <div className="card">
          <h2>Announcements</h2>
          <p>Latest school news and important updates.</p>
          <p className="muted">In Phase 2 this will be fetched from the backend.</p>
        </div>
        <div className="card">
          <h2>Timetable</h2>
          <p>View your class schedule and upcoming sessions.</p>
        </div>
        <div className="card">
          <h2>Results</h2>
          <p>Check exam performance and progress summaries.</p>
        </div>
      </div>

      <div className="cta-row">
        <Link to="/login" className="button primary">
          Login to Portal
        </Link>
      </div>
    </section>
  )
}

