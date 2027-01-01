import { ReactNode } from 'react'
import { Card, CardContent } from './Card'
import { cn } from '@/utils/helpers'

interface KPICardProps {
  title: string
  value: string | number
  change?: string
  changeType?: 'positive' | 'negative' | 'neutral'
  icon?: ReactNode
  trend?: number[]
}

export function KPICard({ title, value, change, changeType = 'neutral', icon, trend }: KPICardProps) {
  const changeColors = {
    positive: 'text-success',
    negative: 'text-danger',
    neutral: 'text-text-secondary',
  }

  return (
    <Card>
      <CardContent className="p-6">
        <div className="flex items-start justify-between">
          <div>
            <p className="kpi-label">{title}</p>
            <p className="kpi-value font-mono">{value}</p>
            {change && (
              <p className={cn('text-sm mt-1 flex items-center gap-1', changeColors[changeType])}>
                {changeType === 'positive' && '↑'}
                {changeType === 'negative' && '↓'}
                {change}
              </p>
            )}
          </div>
          {icon && (
            <div className="w-12 h-12 rounded-xl bg-primary/10 flex items-center justify-center text-primary">
              {icon}
            </div>
          )}
        </div>
        {trend && trend.length > 1 && (
          <div className="mt-4 h-12" aria-hidden="true">
            <svg viewBox="0 0 100 30" className="w-full h-full" preserveAspectRatio="none">
              <path
                d={trend.map((v, i) => `${i === 0 ? 'M' : 'L'}${i * (100 / (trend.length - 1))} ${30 - (v / Math.max(...trend)) * 25}`).join(' ')}
                stroke="currentColor"
                strokeWidth="2"
                fill="none"
                className="text-primary/50"
              />
            </svg>
          </div>
        )}
      </CardContent>
    </Card>
  )
}