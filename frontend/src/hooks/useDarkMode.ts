import { useEffect, useState } from 'react'

type Theme = 'light' | 'dark'

interface UseDarkModeReturn {
  /** Current theme */
  theme: Theme
  /** Is dark mode active */
  isDark: boolean
  /** Toggle between light and dark */
  toggle: () => void
  /** Set specific theme */
  setTheme: (theme: Theme) => void
}

/**
 * Hook for managing dark mode state.
 *
 * Syncs with localStorage and applies 'dark' class to document element.
 * Respects system preference on first visit.
 *
 * @returns Dark mode state and controls
 *
 * @example
 * ```tsx
 * function Header() {
 *   const { isDark, toggle } = useDarkMode()
 *   return <button onClick={toggle}>{isDark ? '☀️' : '🌙'}</button>
 * }
 * ```
 */
export function useDarkMode(): UseDarkModeReturn {
  // Initialize from localStorage or system preference
  const [theme, setThemeState] = useState<Theme>(() => {
    const stored = localStorage.getItem('theme') as Theme | null
    if (stored) return stored

    // Check system preference
    if (window.matchMedia('(prefers-color-scheme: dark)').matches) {
      return 'dark'
    }
    return 'light'
  })

  // Apply theme class to document root
  useEffect(() => {
    const root = document.documentElement
    root.classList.remove('light', 'dark')
    root.classList.add(theme)
    localStorage.setItem('theme', theme)
  }, [theme])

  const toggle = () => {
    setThemeState(prev => prev === 'dark' ? 'light' : 'dark')
  }

  return {
    theme,
    isDark: theme === 'dark',
    toggle,
    setTheme: setThemeState,
  }
}
