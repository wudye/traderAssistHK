// ✅ Suspense 来自 react
import { Suspense } from "react";
import { Outlet } from "react-router-dom";


function PageLoader() {
  return (
    <div className="flex h-[60vh] items-center justify-center text-muted-foreground">
      Loading…
    </div>
  );
}

export function Layout() {
  return (
    <div className="...">
        { /* <Sidebar /> */}

      <main>
        <Suspense fallback={<PageLoader />}>
          <Outlet />   {/* ← Suspense 在这里包裹所有子路由 */}
        </Suspense>
      </main>
    </div>
  );
}
