import { 
  FolderKanban, 
  Search, 
  AlertTriangle, 
  TrendingUp,
  Activity,
  Database,
  Users,
  Link,
  ExternalLink,
  Plus
} from 'lucide-react'
import { useCases } from '@/hooks/useCases'
import { useSources } from '@/hooks/useSources'
import { useCandidateLinks } from '@/hooks/useCandidateLinks'
import { KPICard } from '@/components/ui/KPICard'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/Card'
import { Badge } from '@/components/ui/Badge'
import { Button } from '@/components/ui/Button'
import { LoadingSpinner } from '@/components/ui/LoadingSpinner'
import { formatRelativeTime, getConfidenceColor, getConfidenceLabel } from '@/utils/helpers'
import { cn } from '@/utils/helpers'
import { CaseStatus, CandidateLinkStatus, ConfidenceBand } from '@/types'

export function Dashboard() {
  const { data: casesData, isLoading: casesLoading } = useCases(1, 5)
  const { data: sourcesData, isLoading: sourcesLoading } = useSources(1, 5)
  const { data: linksData, isLoading: linksLoading } = useCandidateLinks(1, 10)

  const openCases = casesData?.items.filter(c => c.status === 'open' || c.status === 'active').length || 0
  const totalSources = sourcesData?.total || 0
  const activeSources = sourcesData?.items.filter(s => s.is_active).length || 0
  const highConfidenceLinks = linksData?.items.filter(l => l.confidence_band === 'high').length || 0
  const pendingLinks = linksData?.items.filter(l => l.status === 'candidate').length || 0

  const recentCases = casesData?.items.slice(0, 5) || []
  const recentLinks = linksData?.items.slice(0, 5) || []

  if (casesLoading || sourcesLoading || linksLoading) {
    return (
      <div className="space-y-6 animate-fade-in">
        <div className="flex items-center justify-between">
          <div>
            <h1 className="text-2xl font-bold text-text-primary">Dashboard</h1>
            <p className="text-text-secondary mt-1">Operational overview of threat intelligence workbench</p>
          </div>
        </div>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
          {[1,2,3,4].map(i => <KPICard key={i} title="Loading..." value="—" />)}
        </div>
      </div>
    )
  }

  return (
    <div className="space-y-6 animate-fade-in">
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
        <div>
          <h1 className="text-2xl font-bold text-text-primary">Command Dashboard</h1>
          <p className="text-text-secondary mt-1">Operational overview of threat intelligence workbench</p>
        </div>
        <div className="flex gap-2">
          <Button variant="primary">
            <Plus className="w-4 h-4" />
            New Case
          </Button>
          <Button variant="secondary">
            <Search className="w-4 h-4" />
            New Investigation
          </Button>
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        <KPICard
          title="Active Cases"
          value={openCases}
          icon={<FolderKanban className="w-6 h-6" />}
          change="+3 this week"
          changeType="positive"
        />
        <KPICard
          title="Data Sources"
          value={`${activeSources}/${totalSources}`}
          icon={<Database className="w-6 h-6" />}
          change={`${totalSources - activeSources} inactive`}
          changeType="neutral"
        />
        <KPICard
          title="Candidate Links"
          value={linksData?.total || 0}
          icon={<Link className="w-6 h-6" />}
          change={`${highConfidenceLinks} high confidence`}
          changeType="positive"
        />
        <KPICard
          title="Pending Review"
          value={pendingLinks}
          icon={<AlertTriangle className="w-6 h-6" />}
          change="Requires analyst disposition"
          changeType="warning"
        />
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <Card>
          <CardHeader className="flex flex-row items-center justify-between">
            <CardTitle>Recent Cases</CardTitle>
            <Button variant="ghost" size="sm">View all</Button>
          </CardHeader>
          <CardContent className="p-0">
            <div className="divide-y divide-metallic-400/5">
              {recentCases.length === 0 ? (
                <div className="p-6 text-center text-text-secondary">No cases yet. Create your first case to begin.</div>
              ) : (
                recentCases.map((caseItem) => (
                  <div key={caseItem.id} className="p-4 hover:bg-surface-800/50 transition-colors flex items-center justify-between">
                    <div className="flex items-center gap-3">
                      <div className="w-10 h-10 rounded-lg bg-primary/10 flex items-center justify-center">
                        <FolderKanban className="w-5 h-5 text-primary" />
                      </div>
                      <div>
                        <p className="font-medium text-text-primary">{caseItem.title}</p>
                        <p className="text-sm text-text-secondary">{caseItem.case_id}</p>
                      </div>
                    </div>
                    <div className="flex items-center gap-3">
                      <Badge variant={caseItem.status === 'active' ? 'high' : caseItem.status === 'open' ? 'medium' : 'low'}>
                        {caseItem.status}
                      </Badge>
                      <span className="text-sm text-text-secondary">{formatRelativeTime(caseItem.updated_at)}</span>
                    </div>
                  </div>
                ))
              )}
            </div>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between">
            <CardTitle>Recent Candidate Links</CardTitle>
            <Button variant="ghost" size="sm">View all</Button>
          </CardHeader>
          <CardContent className="p-0">
            <div className="divide-y divide-metallic-400/5">
              {recentLinks.length === 0 ? (
                <div className="p-6 text-center text-text-secondary">No candidate links generated yet.</div>
              ) : (
                recentLinks.map((link) => (
                  <div key={link.id} className="p-4 hover:bg-surface-800/50 transition-colors">
                    <div className="flex items-center justify-between mb-2">
                      <div className="flex items-center gap-2">
                        <Badge variant={getConfidenceColor(link.score)}>{getConfidenceLabel(link.score)}</Badge>
                        <Badge variant={link.confidence_band === 'high' ? 'high' : link.confidence_band === 'medium' ? 'medium' : 'low'}>
                          {link.confidence_band}
                        </Badge>
                      </div>
                      <Badge variant={link.status === 'accepted' ? 'success' : link.status === 'rejected' ? 'danger' : link.status === 'watch' ? 'warning' : 'default'}>
                        {link.status}
                      </Badge>
                    </div>
                    <div className="flex items-center justify-between text-sm">
                      <span className="text-text-secondary font-mono">{link.candidate_id}</span>
                      <span className="text-text-secondary">{formatRelativeTime(link.generated_at)}</span>
                    </div>
                    <div className="mt-2 flex items-center gap-2">
                      {link.supporting_evidence.slice(0, 3).map((ev, i) => (
                        <Badge key={i} variant="info" className="text-xs">{ev.class}</Badge>
                      ))}
                      {link.supporting_evidence.length > 3 && (
                        <Badge variant="default" className="text-xs">+{link.supporting_evidence.length - 3} more</Badge>
                      )}
                    </div>
                  </div>
                ))
              )}
            </div>
          </CardContent>
        </Card>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <Card className="lg:col-span-2">
          <CardHeader>
            <CardTitle>Activity Timeline</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="space-y-4">
              {[
                { time: '2 min ago', event: 'New observation ingested', source: 'DarkWeb Crawler', type: 'ingestion' },
                { time: '15 min ago', event: 'Candidate link generated', source: 'Entity Resolution', type: 'scoring', confidence: 'high' },
                { time: '1 hour ago', event: 'Analyst disposition recorded', source: 'Analyst J. Smith', type: 'disposition', action: 'accepted' },
                { time: '3 hours ago', event: 'Scheduled ingestion completed', source: 'Threat Feed API', type: 'ingestion' },
                { time: '5 hours ago', event: 'New persona cluster identified', source: 'Stylometry Engine', type: 'analysis' },
              ].map((item, i) => (
                <div key={i} className="flex items-start gap-4">
                  <div className="flex-shrink-0 w-8 h-8 rounded-full bg-primary/10 flex items-center justify-center">
                    <Activity className="w-4 h-4 text-primary" />
                  </div>
                  <div className="flex-1 min-w-0">
                    <p className="font-medium text-text-primary">{item.event}</p>
                    <p className="text-sm text-text-secondary">{item.source} • {item.time}</p>
                  </div>
                  <Badge variant={item.confidence === 'high' ? 'high' : item.confidence === 'medium' ? 'medium' : 'default'}>
                    {item.confidence || item.type}
                  </Badge>
                </div>
              ))}
            </div>
          </CardContent>
        </Card>

        <Card>
          <CardHeader>
            <CardTitle>Source Health</CardTitle>
          </CardHeader>
          <CardContent className="p-0">
            <div className="divide-y divide-metallic-400/5">
              {(sourcesData?.items || []).map((source) => (
                <div key={source.id} className="p-4 hover:bg-surface-800/50 transition-colors flex items-center justify-between">
                  <div className="flex items-center gap-3">
                    <div className={cn(
                      'w-2 h-2 rounded-full',
                      source.is_active ? 'bg-success' : 'bg-text-secondary'
                    )} />
                    <div>
                      <p className="font-medium text-text-primary text-sm">{source.name}</p>
                      <p className="text-xs text-text-secondary">{source.type}</p>
                    </div>
                  </div>
                  <div className="text-right">
                    <Badge variant={source.reliability === 'high' ? 'high' : source.reliability === 'medium' ? 'medium' : 'low'}>
                      {source.reliability}
                    </Badge>
                    <p className="text-xs text-text-secondary mt-1">
                      {source.last_successful_run ? formatRelativeTime(source.last_successful_run) : 'Never'}
                    </p>
                  </div>
                </div>
              ))}
              {(!sourcesData?.items || sourcesData.items.length === 0) && (
                <div className="p-6 text-center text-text-secondary">No sources configured</div>
              )}
            </div>
          </CardContent>
        </Card>
      </div>
    </div>
  )
}