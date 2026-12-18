# state-management — Extended Reference Guide

## 3. Atomic Zustand Slice with Selector Memoization

```typescript
import { create } from "zustand";

interface WorkspaceState {
  isSidebarOpen: boolean;
  activeFilter: string;
  toggleSidebar: () => void;
  setActiveFilter: (filter: string) => void;
}

export const useWorkspaceStore = create<WorkspaceState>((set) => ({
  isSidebarOpen: true,
  activeFilter: "all",
  toggleSidebar: () => set((state) => ({ isSidebarOpen: !state.isSidebarOpen })),
  setActiveFilter: (activeFilter) => set({ activeFilter })
}));

// ✅ DEFENSIVE: Granular memoized selector prevents re-rendering on unrelated state changes
export function useSidebarOpen(): boolean {
  return useWorkspaceStore((state) => state.isSidebarOpen);
}
```

---

## 4. State Management Verification CLI

Audit your codebase for boolean explosions and un-memoized store subscriptions:

```bash
python3 skills/state-management/scripts/verify_state_hygiene.py --path . --strict
```

Audited Rules:
- `STATE-BOOLEAN-EXPLOSION`: Flags components using multiple simultaneous boolean status flags.
- `STATE-UNMEMOIZED-STORE-SUBSCRIPTION`: Flags consuming an entire Zustand/Redux store without a selector.
- `STATE-RAW-STRING-QUERY-KEY`: Flags raw un-namespaced query key strings in `useQuery`.
