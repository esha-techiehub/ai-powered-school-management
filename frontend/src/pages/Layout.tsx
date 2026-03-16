import React from 'react'
import { Link, NavLink, Outlet, useLocation } from 'react-router-dom'

const navItems = [
  { to: '/dashboard', label: 'Dashboard' },
  { to: '/timetable', label: 'Timetable' },
  { to: '/results', label: 'Results' },
]

export const Layout: React.FC = () => {
  const location = useLocation()

  return (
    <div className="app-shell">
      <header className="topbar">
        <button className="menu-button" aria-label="Toggle menu">
          ☰
        </button>
        <div className="topbar-title">
          <span className="school-name">Hanuman School</span>
          <span className="school-location">Bangalore</span>
        </div>
        <div className="topbar-right">
          <div className="contact-info">
            <span>Contact: 888xxxxxx</span>
            <span>Email: xxxxxxxxxxxx.com</span>
          </div>
          <div className="profile">
            <div className="avatar">HS</div>
            <span className="profile-name">Profile</span>
          </div>
        </div>
      </header>

      <div className="layout-body">
        <aside className="sidebar">
          <div className="sidebar-header">
            <Link to="/" className="sidebar-logo">
              HS
            </Link>
            <span className="sidebar-title">Menu</span>
          </div>
          <nav className="sidebar-nav">
            <NavLink
              to="/"
              end
              className={({ isActive }) => (isActive ? 'nav-link active' : 'nav-link')}
            >
              Landing
            </NavLink>
            <NavLink
              to="/login"
              className={({ isActive }) => (isActive ? 'nav-link active' : 'nav-link')}
            >
              Login
            </NavLink>
            {navItems.map((item) => (
              <NavLink
                key={item.to}
                to={item.to}
                className={({ isActive }) => (isActive ? 'nav-link active' : 'nav-link')}
              >
                {item.label}
              </NavLink>
            ))}
          </nav>
        </aside>

        <main className="content">
          <Outlet />
        </main>
      </div>
    </div>
  )
}

