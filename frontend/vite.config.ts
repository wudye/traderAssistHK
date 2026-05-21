import { defineConfig, loadEnv } from 'vite'
import react from '@vitejs/plugin-react'
import tailwindcss from '@tailwindcss/vite'
import path from "path"

const PROXY_PATHS = [
  "/runs", "/sessions", "/swarm/presets", "/swarm/runs",
  "/settings/llm", "/settings/data-sources", "/correlation",
  "/upload", "/shadow-reports", "/alpha","/temptest"
];

export default defineConfig(({ mode }) => {
  const env = loadEnv(mode, process.cwd(), "");  // ← 在函数体内
  const apiTarget = env.VITE_API_URL || "http://localhost:8000";

  return {
    plugins: [react(), tailwindcss()],
    resolve: {
      alias: { "@": path.resolve(__dirname, "src") }
    },
    server: {
      port: 5899,
      proxy: Object.fromEntries(
        PROXY_PATHS.map((p) => [p, { target: apiTarget, changeOrigin: true }])
      )
    },
    build: {
      rollupOptions: {  // 注意是 rollupOptions，不是 rolldownOptions
        output: {
         manualChunks(id: string) {   // ← 改为函数
            if (id.includes('node_modules/react')) return 'vendor-react';
            if (id.includes('node_modules/react-dom')) return 'vendor-react';
            if (id.includes('node_modules/react-router-dom')) return 'vendor-react';
            if (id.includes('node_modules/echarts')) return 'vendor-charts';
            },
        }
      }
    }
  };
});
