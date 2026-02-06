# Stock Trading WebUI - Frontend

React frontend for quantitative trading platform with Vite, TypeScript, and shadcn/ui.

## Tech Stack

- **Framework**: React 18
- **Build Tool**: Vite 5
- **Language**: TypeScript 5
- **Component Library**: shadcn/ui (Radix UI + Tailwind CSS)
- **State Management**: Zustand
- **Data Fetching**: TanStack Query (React Query)
- **Styling**: Tailwind CSS with dark mode
- **Testing**: Vitest + React Testing Library

## Quick Start

### Prerequisites

- Node.js 18 or higher
- npm (comes with Node.js)

### Installation

```bash
# Install dependencies
npm install

# Copy environment template
cp .env.example .env

# Start development server
npm run dev
```

The application will be available at http://localhost:5173

## Project Structure

```
frontend/
├── src/
│   ├── main.tsx             # Application entry point
│   ├── App.tsx              # Root component
│   ├── components/
│   │   ├── ui/              # shadcn/ui components
│   │   └── layout/          # Layout components
│   ├── pages/               # Page components
│   ├── hooks/               # Custom React hooks
│   ├── lib/                 # Utilities and helpers
│   ├── stores/              # Zustand stores
│   ├── styles/              # Global styles
│   └── config/              # Configuration
├── tests/                   # Test files
├── public/                  # Static assets
├── index.html               # HTML entry point
├── package.json             # Dependencies
├── tsconfig.json            # TypeScript config
├── vite.config.ts           # Vite config
├── tailwind.config.js       # Tailwind config
└── components.json          # shadcn/ui config
```

## Development

### Run Development Server

```bash
npm run dev
```

Hot-reload is enabled - changes appear in < 1 second.

### Run Tests

```bash
# Run tests in watch mode
npm run test

# Run tests once
npm run test:run

# Run tests with coverage
npm run test:coverage

# Run tests with UI
npm run test:ui
```

### Code Quality

```bash
# Linting
npm run lint

# Auto-fix linting issues
npm run lint:fix

# Type checking
npm run type-check

# Run all checks
npm run check
```

### Build for Production

```bash
# Build optimized bundle
npm run build

# Preview production build
npm run preview
```

## Adding shadcn/ui Components

```bash
# Add a new component
npx shadcn-ui add [component-name]

# Examples
npx shadcn-ui add button
npx shadcn-ui add card
npx shadcn-ui add dialog
```

Components are copied into `src/components/ui/` and can be customized freely.

## Environment Variables

See `.env.example` for configuration:

- `VITE_API_BASE_URL`: Backend API URL (default: http://localhost:8000)

## Features

### Dark Mode

The application includes built-in dark mode support:
- Automatically detects system preference
- Toggle via UI button
- Persists choice to localStorage
- Smooth theme transitions

### Responsive Design

- Desktop and tablet support via Tailwind responsive utilities
- Mobile-first approach
- Tested on Chrome, Firefox, Safari

### Performance

- Initial load: < 2 seconds
- Hot-reload: < 1 second
- Code splitting for optimal bundle size
- Lazy loading for route-based components

## API Integration

The frontend connects to the backend API at `http://localhost:8000` (configurable via `.env`).

API requests are proxied through Vite during development to avoid CORS issues.

## Troubleshooting

### Port Already in Use

Change the port in `vite.config.ts` or set `PORT` environment variable:

```bash
PORT=3000 npm run dev
```

### Hot-Reload Not Working (Linux)

Increase file watcher limit:

```bash
echo fs.inotify.max_user_watches=524288 | sudo tee -a /etc/sysctl.conf
sudo sysctl -p
```

### CORS Errors

Verify that:
1. Backend is running at the URL specified in `.env`
2. Backend CORS configuration includes frontend URL
3. Vite proxy is configured in `vite.config.ts`

## IDE Setup

### VS Code Extensions

Recommended extensions:
- ESLint
- Tailwind CSS IntelliSense
- Prettier
- TypeScript Importer

## Contributing

See the main project README for contribution guidelines.

## License

See LICENSE file in the project root.
