// eslint-disable-next-line react-refresh/only-export-components

import {createBrowserRouter} from "react-router-dom";
import {Layout} from "@/components/Layout.tsx"
import { lazy } from "react";

const Home = lazy(() => import("@/pages/Home"));
const Temp = lazy(() => import("@/pages/Temp"));    // ← 加上

export const Routers = createBrowserRouter([{
    element: <Layout />,
    children: [
        {path: "/", element: <Home />},
        {path: "/temp",  element: <Temp />},
    ]
}])



{/*
import { createBrowserRouter } from "react-router-dom";
import { Layout } from "@/components/layout/Layout";

export const router = createBrowserRouter([
  {
    element: <Layout />,
    children: [
      { path: "/",                lazy: () => import("@/pages/Home") },
      { path: "/agent",           lazy: () => import("@/pages/Agent") },
      { path: "/settings",        lazy: () => import("@/pages/Settings") },
      { path: "/runs/:runId",     lazy: () => import("@/pages/RunDetail") },
      { path: "/compare",         lazy: () => import("@/pages/Compare") },
      { path: "/correlation",     lazy: () => import("@/pages/Correlation") },
      { path: "/alpha-zoo",       lazy: () => import("@/pages/AlphaZoo") },
      { path: "/alpha-zoo/bench", lazy: () => import("@/pages/AlphaZoo") },
      { path: "/alpha-zoo/:alphaId", lazy: () => import("@/pages/AlphaZoo") },
    ],
  },
]);


*/}