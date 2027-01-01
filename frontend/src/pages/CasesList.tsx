import { useState } from 'react'
import { Plus, Search, Filter, ChevronDown, MoreVertical, Edit, Trash2, Eye } from 'lucide-react'
import { useCases, useCreateCase } from '@/hooks/useCases'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/Card'
import { Button } from '@/components/ui/Button'
import { Input } from '@/components/ui/Input'
import { Select } from '@/components/ui/Select'
import { Badge } from '@/components/ui/Badge'
import { DataTable, Pagination } from '@/components/ui/DataTable'
import { Modal } from '@/components/ui/Modal'
import { formatDate, formatRelativeTime, cn } from '@/utils/helpers'
import { CaseStatus, Case } from '@/types'

export function CasesList() {
  const [page, setPage] = useState(1)
  const [pageSize, setPageSize] = useState(20)
  const [statusFilter, setStatusFilter] = useState<CaseStatus | ''>('')
  const [searchQuery, setSearchQuery] = useState('')
  const [showCreateModal, setShowCreateModal] = useState(false)
  const [newCase, setNewCase] = useState({ case_id: '', title: '', description: '' })

  const { data, isLoading } = useCases(page, pageSize, statusFilter || undefined)
  const createCase = useCreateCase()

  const columns = [
    {
      key: 'case_id',
      header: 'Case ID',
      render: (row: Case) => <span className="font-mono font-medium">{row.case_id}</span>,
    },
    {
      key: 'title',
      header: 'Title',
      render: (row: Case) => <span className="font-medium">{row.title}</span>,
    },
    {
      key: 'status',
      header: 'Status',
      render: (row: Case) => (
        <Badge variant={
          row.status === 'active' ? 'high' : 
          row.status === 'open' ? 'medium' : 
          row.status === 'closed' ? 'low' : 'default'
        }>
          {row.status}
        </Badge>
      ),
    },
    {
      key: 'analyst',
      header: 'Analyst',
      render: (row: Case) => row.analyst_id ? `Analyst ${row.analyst_id.slice(0, 8)}` : '—',
    },
    {
      key: 'updated',
      header: 'Last Updated',
      render: (row: Case) => <span>{formatRelativeTime(row.updated_at)}</span>,
    },
    {
      key: 'actions',
      header: '',
      render: (row: Case) => (
        <div className="flex items-center gap-2">
          <Button variant="ghost" size="sm" onClick={() => window.location.href = `/cases/${row.id}`} aria-label="View case">
            <Eye className="w-4 h-4" />
          </Button>
          <Button variant="ghost" size="sm" aria-label="Edit case">
            <Edit className="w-4 h-4" />
          </Button>
          <Button variant="ghost" size="sm" className="text-danger" aria-label="Delete case">
            <Trash2 className="w-4 h-4" />
          </Button>
        </div>
      ),
    },
  ]

  const handleCreateCase = async (e: React.FormEvent) => {
    e.preventDefault()
    try {
      await createCase.mutateAsync({
        case_id: newCase.case_id,
        title: newCase.title,
        description: newCase.description || undefined,
        status: 'open',
      })
      setShowCreateModal(false)
      setNewCase({ case_id: '', title: '', description: '' })
    } catch (error) {
      console.error('Failed to create case:', error)
    }
  }

  return (
    <div className="space-y-6 animate-fade-in">
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
        <div>
          <h1 className="text-2xl font-bold text-text-primary">Cases</h1>
          <p className="text-text-secondary mt-1">Manage investigation cases</p>
        </div>
        <Button onClick={() => setShowCreateModal(true)}>
          <Plus className="w-4 h-4" />
          New Case
        </Button>
      </div>

      <Card>
        <CardContent className="p-4">
          <div className="flex flex-col sm:flex-row gap-4">
            <div className="relative flex-1">
              <Search className="absolute left-3 top-1/2 -translate-y-1/2 w-5 h-5 text-text-secondary" />
              <input
                type="search"
                placeholder="Search cases..."
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
                className="input pl-10"
              />
            </div>
            <Select
              value={statusFilter}
              onChange={(e) => setStatusFilter(e.target.value as CaseStatus)}
              options={[
                { value: '', label: 'All Statuses' },
                { value: 'open', label: 'Open' },
                { value: 'active', label: 'Active' },
                { value: 'closed', label: 'Closed' },
                { value: 'archived', label: 'Archived' },
              ]}
              className="w-full sm:w-48"
            />
          </div>
        </CardContent>
      </Card>

      <Card>
        <CardContent className="p-0">
          <DataTable
            columns={columns}
            data={data?.items || []}
            keyExtractor={(row) => row.id}
            isLoading={isLoading}
            emptyMessage="No cases found. Create your first case to get started."
            onRowClick={(row) => window.location.href = `/cases/${row.id}`}
          />
          {data && (
            <Pagination
              page={page}
              pageSize={pageSize}
              total={data.total}
              onPageChange={setPage}
              onPageSizeChange={setPageSize}
            />
          )}
        </CardContent>
      </Card>

      <Modal
        isOpen={showCreateModal}
        onClose={() => setShowCreateModal(false)}
        title="Create New Case"
        description="Enter the details for your new investigation case."
      >
        <form onSubmit={handleCreateCase} className="space-y-4">
          <Input
            label="Case ID"
            value={newCase.case_id}
            onChange={(e) => setNewCase({ ...newCase, case_id: e.target.value })}
            placeholder="DW-2026-001"
            required
          />
          <Input
            label="Title"
            value={newCase.title}
            onChange={(e) => setNewCase({ ...newCase, title: e.target.value })}
            placeholder="ShadowX Investigation"
            required
          />
          <div>
            <label className="label">Description</label>
            <textarea
              value={newCase.description}
              onChange={(e) => setNewCase({ ...newCase, description: e.target.value })}
              placeholder="Optional description..."
              className="input min-h-[100px] resize-y"
              rows={4}
            />
          </div>
          <div className="flex justify-end gap-3 pt-4">
            <Button type="button" variant="secondary" onClick={() => setShowCreateModal(false)}>
              Cancel
            </Button>
            <Button type="submit" loading={createCase.isPending}>
              Create Case
            </Button>
          </div>
        </form>
      </Modal>
    </div>
  )
}