import { describe, it, expect, vi } from 'vitest'
import { render, screen } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { Header } from '@/components/layout/Header'

describe('Header Component', () => {
  it('renders header with title', () => {
    render(<Header title="Test App" onThemeToggle={() => {}} isDark={false} />)

    expect(screen.getByText('Test App')).toBeInTheDocument()
  })

  it('calls onThemeToggle when button clicked', async () => {
    const user = userEvent.setup()
    const handleToggle = vi.fn()

    render(<Header title="Test App" onThemeToggle={handleToggle} isDark={false} />)

    const button = screen.getByRole('button', { name: /toggle theme/i })
    await user.click(button)

    expect(handleToggle).toHaveBeenCalledTimes(1)
  })

  it('displays correct icon based on isDark prop', () => {
    const { rerender } = render(
      <Header title="Test App" onThemeToggle={() => {}} isDark={false} />
    )

    expect(screen.getByText('🌙')).toBeInTheDocument()

    rerender(<Header title="Test App" onThemeToggle={() => {}} isDark={true} />)

    expect(screen.getByText('☀️')).toBeInTheDocument()
  })
})
