# Frontend

React + TypeScript + Vite (`DEC-031`). Charts: ECharts. Campus map: Three.js / React Three Fiber with a 2D fallback.

UI components: Tailwind CSS + shadcn/ui (`DEC-037`). shadcn/ui copies components into this repo over Radix primitives, so the code stays ours.

Candidate, not decided: TanStack Query for server state.

Nothing is implemented yet: the presentation stage is deferred (`OPEN-008`). Do not create components before the UI task exists.

## Planned setup, when the UI task starts

1. `npm create vite@latest . -- --template react-ts`
2. Install Tailwind CSS and its Vite plugin.
3. `npx shadcn@latest init`
4. Add components on demand: `npx shadcn@latest add <componente>`
5. Pin every dependency in a lockfile.
