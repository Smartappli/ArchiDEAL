import { defineConfig, loadEnv } from "vite";
import react from "@vitejs/plugin-react";

export default defineConfig(({ mode }) => {
  const env = loadEnv(mode, ".", "");

  return {
    plugins: [react()],
    server: {
      host: "127.0.0.1",
      port: 5173,
      proxy: {
        "/ioarrhost": {
          target: env.IOARRHOST_PROXY_TARGET ?? "http://127.0.0.1:8000",
          changeOrigin: true,
          rewrite: (path) => path.replace(/^\/ioarrhost/, ""),
        },
        "/ioarriot": {
          target: env.IOARRIOT_PROXY_TARGET ?? "http://127.0.0.1:8090",
          changeOrigin: true,
          rewrite: (path) => path.replace(/^\/ioarriot/, ""),
        },
        "/ioarrdata/core": {
          target: env.IOARRDATA_CORE_PROXY_TARGET ?? "http://127.0.0.1:7000",
          changeOrigin: true,
          rewrite: (path) => path.replace(/^\/ioarrdata\/core/, ""),
        },
        "/ioarrdata/gps": {
          target: env.IOARRDATA_GPS_PROXY_TARGET ?? "http://127.0.0.1:7001",
          changeOrigin: true,
          rewrite: (path) => path.replace(/^\/ioarrdata\/gps/, ""),
        },
        "/ioarrdata/sensor": {
          target: env.IOARRDATA_SENSOR_PROXY_TARGET ?? "http://127.0.0.1:7002",
          changeOrigin: true,
          rewrite: (path) => path.replace(/^\/ioarrdata\/sensor/, ""),
        },
      },
    },
  };
});
