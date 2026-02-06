interface HeaderProps {
  title: string
  onThemeToggle: () => void
  isDark: boolean
}

/**
 * Application header with navigation and theme toggle.
 *
 * @param props - Header component props
 * @returns Header component
 */
export function Header({ title, onThemeToggle, isDark }: HeaderProps) {
  return (
    <header className="border-b border-border bg-background">
      <div className="container mx-auto flex items-center justify-between px-4 py-3">
        <h1 className="text-xl font-bold">{title}</h1>
        <button
          onClick={onThemeToggle}
          className="rounded-md px-3 py-2 hover:bg-accent transition-colors"
          aria-label="Toggle theme"
        >
          {isDark ? '☀️' : '🌙'}
        </button>
      </div>
    </header>
  )
}
