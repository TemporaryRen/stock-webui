import { ReactNode } from 'react'

interface LayoutProps {
  children: ReactNode
}

/**
 * Layout wrapper component for page content.
 *
 * Provides consistent spacing and responsive design across all pages.
 *
 * @param props - Layout component props
 * @returns Layout component
 */
export function Layout({ children }: LayoutProps) {
  return (
    <div className="min-h-screen bg-background text-foreground">
      {children}
    </div>
  )
}
