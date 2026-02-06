/**
 * Landing page component.
 *
 * Displays welcome message and confirms successful setup.
 */
export function Home() {
  return (
    <div className="container mx-auto px-4 py-8">
      <div className="max-w-2xl mx-auto">
        <div className="rounded-lg border border-border bg-card p-8 shadow-sm">
          <h2 className="text-3xl font-bold mb-4">
            Welcome to Stock Trading WebUI
          </h2>
          <p className="text-muted-foreground mb-6">
            Your quantitative trading platform is ready! This is the landing page
            confirming successful frontend framework setup.
          </p>
          <div className="rounded-md bg-primary/10 border border-primary/20 p-4">
            <h3 className="font-semibold mb-2 text-primary">Setup Complete</h3>
            <ul className="text-sm space-y-1 text-muted-foreground">
              <li>✓ React + TypeScript + Vite configured</li>
              <li>✓ Tailwind CSS styling active</li>
              <li>✓ Dark mode support enabled</li>
              <li>✓ Component library ready</li>
            </ul>
          </div>
        </div>
      </div>
    </div>
  )
}
