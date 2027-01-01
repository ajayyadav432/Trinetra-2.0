import { HTMLAttributes, forwardRef } from 'react'
import { cn } from '@/utils/helpers'

interface BadgeProps extends HTMLAttributes<HTMLSpanElement> {
  variant?: 'default' | 'low' | 'medium' | 'high' | 'danger' | 'success' | 'warning' | 'info'
}

export const Badge = forwardRef<HTMLSpanElement, BadgeProps>(
  ({ className, variant = 'default', children, ...props }, ref) => {
    const variants = {
      default: 'bg-metallic-400/10 text-metallic-300',
      low: 'bg-warning/20 text-warning',
      medium: 'bg-primary/20 text-primary',
      high: 'bg-success/20 text-success',
      danger: 'bg-danger/20 text-danger',
      success: 'bg-success/20 text-success',
      warning: 'bg-warning/20 text-warning',
      info: 'bg-blue-500/20 text-blue-400',
    }

    return (
      <span
        ref={ref}
        className={cn(
          'inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium',
          variants[variant],
          className
        )}
        {...props}
      >
        {children}
      </span>
    )
  }
)

Badge.displayName = 'Badge'