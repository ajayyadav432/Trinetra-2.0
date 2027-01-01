import { Menu, Bell, User, Search, Command, ChevronDown } from 'lucide-react'
import { useState, ReactNode } from 'react'
import { cn } from '@/utils/helpers'

interface HeaderProps {
  onMenuClick: () => void
  children?: ReactNode
}

export function Header({ onMenuClick, children }: HeaderProps) {
  const [searchQuery, setSearchQuery] = useState('')
  const [showNotifications, setShowNotifications] = useState(false)
  const [showUserMenu, setShowUserMenu] = useState(false)

  const notifications = [
    { id: 1, title: 'New candidate link detected', time: '2m ago', read: false },
    { id: 2, title: 'Ingestion completed: DarkWeb Crawler', time: '15m ago', read: false },
    { id: 3, title: 'Threshold alert: High confidence link', time: '1h ago', read: true },
  ]

  return (
    <header className="h-16 bg-surface-900/80 backdrop-blur-xs border-b border-metallic-400/10 sticky top-0 z-30">
      <div className="h-full px-4 lg:px-6 flex items-center justify-between gap-4">
        <div className="flex items-center gap-4 lg:hidden">
          <button
            className="p-2 rounded-lg hover:bg-surface-800 text-text-secondary"
            onClick={onMenuClick}
            aria-label="Open navigation"
          >
            <Menu className="w-6 h-6" />
          </button>
        </div>

        <div className="flex-1 max-w-xl hidden lg:block">
          <div className="relative">
            <Search className="absolute left-3 top-1/2 -translate-y-1/2 w-5 h-5 text-text-secondary" aria-hidden="true" />
            <input
              type="search"
              placeholder="Search cases, entities, handles... (⌘K)"
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              className="input pl-10 pr-10 bg-background-900"
              aria-label="Global search"
            />
            <kbd className="absolute right-3 top-1/2 -translate-y-1/2 hidden sm:inline-flex items-center gap-1 px-2 py-0.5 text-xs text-text-secondary bg-background-900 rounded">
              <Command className="w-3 h-3" />
              K
            </kbd>
          </div>
        </div>

        <div className="flex items-center gap-2">
          {children}

          <button
            className={cn(
              'relative p-2 rounded-lg hover:bg-surface-800 text-text-secondary transition-colors',
              showNotifications && 'bg-surface-800'
            )}
            onClick={() => setShowNotifications(!showNotifications)}
            aria-label="Notifications"
            aria-expanded={showNotifications}
          >
            <Bell className="w-5 h-5" />
            {notifications.some(n => !n.read) && (
              <span className="absolute top-1 right-1 w-2 h-2 bg-danger rounded-full" />
            )}
          </button>

          {showNotifications && (
            <div className="absolute right-0 top-full mt-2 w-80 card-glass shadow-glass animate-fade-in">
              <div className="p-3 border-b border-metallic-400/10 flex items-center justify-between">
                <h3 className="font-medium">Notifications</h3>
                <button className="text-sm text-primary hover:underline">Mark all read</button>
              </div>
              <div className="max-h-64 overflow-y-auto">
                {notifications.map((notif) => (
                  <button
                    key={notif.id}
                    className={cn(
                      'w-full p-3 text-left hover:bg-surface-800/50 transition-colors',
                      !notif.read && 'bg-primary/5'
                    )}
                  >
                    <p className="text-sm font-medium text-text-primary">{notif.title}</p>
                    <p className="text-xs text-text-secondary mt-0.5">{notif.time}</p>
                  </button>
                ))}
              </div>
              <div className="p-3 border-t border-metallic-400/10">
                <button className="w-full text-center text-sm text-primary hover:underline">View all notifications</button>
              </div>
            </div>
          )}

          <div className="relative">
            <button
              className="flex items-center gap-2 p-2 rounded-lg hover:bg-surface-800 text-text-secondary transition-colors"
              onClick={() => setShowUserMenu(!showUserMenu)}
              aria-label="User menu"
              aria-expanded={showUserMenu}
            >
              <div className="w-8 h-8 rounded-full bg-primary/20 flex items-center justify-center">
                <User className="w-5 h-5 text-primary" />
              </div>
              <span className="hidden md:block text-sm font-medium">Analyst</span>
              <ChevronDown className="w-4 h-4 hidden md:block" />
            </button>

            {showUserMenu && (
              <div className="absolute right-0 top-full mt-2 w-48 card-glass shadow-glass animate-fade-in">
                <div className="p-3 border-b border-metallic-400/10">
                  <p className="font-medium text-text-primary">Analyst User</p>
                  <p className="text-sm text-text-secondary">analyst@sih26151.local</p>
                </div>
                <NavLink
                  to="/settings"
                  className="block px-3 py-2 text-sm text-text-secondary hover:text-text-primary hover:bg-surface-800/50"
                  onClick={() => setShowUserMenu(false)}
                >
                  Settings
                </NavLink>
                <button className="w-full px-3 py-2 text-left text-sm text-text-secondary hover:text-text-primary hover:bg-surface-800/50">
                  Sign out
                </button>
              </div>
            )}
          </div>
        </div>
      </div>
    </header>
  )
}