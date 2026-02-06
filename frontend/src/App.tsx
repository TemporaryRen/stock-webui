import { useDarkMode } from '@/hooks/useDarkMode'
import { Header } from '@/components/layout/Header'
import { Layout } from '@/components/layout/Layout'
import { Home } from '@/pages/Home'

function App() {
  const { isDark, toggle } = useDarkMode()

  return (
    <Layout>
      <Header title="Stock Trading Platform" onThemeToggle={toggle} isDark={isDark} />
      <main>
        <Home />
      </main>
    </Layout>
  )
}

export default App
