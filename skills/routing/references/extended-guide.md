# routing — Extended Reference Guide

## 3. Pure Route Orchestrator & Type-Safe Params (TypeScript)

```typescript
// app/(dashboard)/projects/[projectId]/page.tsx
import { notFound } from "next/navigation";
import { z } from "zod";
import { ProjectDetailContainer } from "@/features/projects/components/ProjectDetailContainer";
import { getProjectById } from "@/features/projects/server/projectService";

const RouteParamsSchema = z.object({
  projectId: z.string().uuid("Invalid project identifier")
});

interface PageProps {
  params: Promise<{ projectId: string }>;
}

export default async function ProjectPage({ params }: PageProps) {
  const resolvedParams = await params;
  const parsed = RouteParamsSchema.safeParse(resolvedParams);

  if (!parsed.success) {
    notFound();
  }

  const project = await getProjectById(parsed.data.projectId);
  if (!project) {
    notFound();
  }

  return <ProjectDetailContainer project={project} />;
}
```

---

## 4. Routing Architecture Verification CLI

Audit your routing tree for missing error/loading boundaries and deep layout nesting:

```bash
python3 skills/routing/scripts/verify_routing_architecture.py --path . --strict
```

Audited Rules:
- `ROUTING-MISSING-LOADING-BOUNDARY`: Flags dynamic segments (`[id]`) missing a sibling `loading.tsx` or skeleton.
- `ROUTING-MISSING-ERROR-BOUNDARY`: Flags dynamic segments missing a sibling `error.tsx` boundary.
- `ROUTING-EXCESSIVE-LAYOUT-DEPTH`: Flags route trees exceeding 4 nested layout levels.
- `ROUTING-POLLUTED-PAGE-ENTRYPOINT`: Flags `page.tsx` files exceeding 100 lines with co-located business components.
