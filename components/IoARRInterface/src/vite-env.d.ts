/// <reference types="vite/client" />

interface ImportMetaEnv {
  readonly VITE_IOARRHOST_API_URL?: string;
  readonly VITE_IOARRIOT_API_URL?: string;
  readonly VITE_IOARRDATA_API_URL?: string;
  readonly VITE_IOARRDATA_CORE_API_URL?: string;
  readonly VITE_IOARRDATA_GPS_API_URL?: string;
  readonly VITE_IOARRDATA_SENSOR_API_URL?: string;
}

interface ImportMeta {
  readonly env: ImportMetaEnv;
}

declare module "*.css";
