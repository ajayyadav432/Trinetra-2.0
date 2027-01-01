import { NavLink, useLocation } from 'react-router-dom'
import { 
  LayoutDashboard, 
  FolderKanban, 
  Search, 
  Database, 
  Network, 
  AlertTriangle,
  FileText,
  Settings,
  ChevronLeft,
  Shield,
  Target,
  BarChart2
} from 'lucide-react'
import { cn } from '@/utils/helpers'

interface SidebarProps {
  isOpen: boolean
  onClose: () => void
}

const navigation = [
  { name: 'Dashboard', href: '/dashboard', icon: LayoutDashboard },
  { name: 'Cases', href: '/cases', icon: FolderKanban },
  { name: 'Investigations', href: '/investigations', icon: Target },
  { name: 'Sources', href: '/sources', icon: Database },
  { name: 'Alerts', href: '/alerts', icon: AlertTriangle },
  { name: 'Reports', href: '/reports', icon: FileText },
  { name: 'Settings', href: '/settings', icon: Settings },
]

export function Sidebar({ isOpen, onClose }: SidebarProps) {
  const location = useLocation()

  return (
    <aside
      className={cn(
        'fixed lg:static inset-y-0 left-0 z-50 w-64 bg-surface-900 border-r border-metallic-400/10',
        'flex flex-col transition-transform duration-300 ease-in-out',
        'lg:translate-x-0',
        isOpen ? 'translate-x-0' : '-translate-x-full lg:translate-x-0'
      )}
      aria-label="Main navigation"
    >
      <div className="flex h-16 items-center justify-between px-4 border-b border-metallic-400/10">
        <div className="flex items-center gap-2">
          <div className="w-8 h-8 rounded-lg bg-primary flex items-center justify-center">
            <Shield className="w-5 h-5 text-white" />
          </div>
          <span className="font-semibold text-text-primary text-lg">SIH26151</span>
        </div>
        <button
          className="lg:hidden p-1 rounded-lg hover:bg-surface-800 text-text-secondary"
          onClick={onClose}
          aria-label="Close navigation"
        >
          <ChevronLeft className="w-5 h-5" />
        </button>
      </div>

      <nav className="flex-1 px-3 py-4 space-y-1 overflow-y-auto" role="navigation" aria-label="Main">
        {navigation.map((item) => (
          <NavLink
            key={item.name}
            to={item.href}
            onClick={onClose}
            className={({ isActive }) =>
              cn(
                'nav-link',
                isActive && 'nav-link-active'
              )
            }
            aria-current={location.pathname === item.href ? 'page' : undefined}
          >
            <item.icon className="w-5 h-5 flex-shrink-0" aria-hidden="true" />
            <span>{item.name}</span>
          </NavLink>
        ))}
      </nav>

      <div className="p-3 border-t border-metallic-400/10">
        <div className="card p-3">
          <div className="flex items-center gap-2 text-sm text-text-secondary mb-2">
            <BarChart2 className="w-4 h-4" />
            <span>Quick Stats</span>
          </div>
          <div className="grid grid-cols-2 gap-2 text-center">
            <div className="p-2 rounded-lg bg-surface-800/50">
              <div className="text-lg font-bold text-text-primary font-mono">24</div>
              <div className="text-xs text-text-secondary">Active Cases</div>
            </div>
            <div className="p-2 rounded-lg bg-surface-800/50">
              <div className="text-lg font-bold text-text-primary font-mono">1,247</div>
              <div className="text-xs text-text-secondary">Entities</div>
            </div>
            <div className="p-2 rounded-lg bg-surface-800/50">
              <div className="text-lg font-bold text-text-primary font-mono">89</div>
              <div className="text-xs text-text-secondary">Candidate Links</div>
            </div>
            <div className="p-2 rounded-lg bg-surface-800/50">
              <div className="text-lg font-bold text-text-primary font-mono">12</div>
              <div className="text-xs text-text-secondary">Sources</div>
            </div>
          </div>
        </div>
      </div>
    </aside>
  )
}