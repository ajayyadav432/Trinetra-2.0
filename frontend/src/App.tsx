import { Routes, Route, Navigate } from 'react-router-dom'
import { Layout } from '@/components/Layout'
import { Dashboard } from '@/pages/Dashboard'
import { CasesList } from '@/pages/CasesList'
import { CaseWorkspace } from '@/pages/CaseWorkspace'
import { SourcesPage } from '@/pages/SourcesPage'
import { EntityExplorer } from '@/pages/EntityExplorer'
import { SettingsPage } from '@/pages/SettingsPage'
import { LoadingSpinner } from '@/components/ui/LoadingSpinner'

function App() {
  return (
    <Routes>
      <Route path="/" element={<Navigate to="/dashboard" replace />} />
      <Route element={<Layout />}>
        <Route path="/dashboard" element={<Dashboard />} />
        <Route path="/cases" element={<CasesList />} />
        <Route path="/cases/:caseId" element={<CaseWorkspace />} />
        <Route path="/sources" element={<SourcesPage />} />
        <Route path="/entities" element={<EntityExplorer />} />
        <Route path="/settings" element={<SettingsPage />} />
      </Route>
      <Route path="*" element={<Navigate to="/dashboard" replace />} />
    </Routes>
  )
}

export default App