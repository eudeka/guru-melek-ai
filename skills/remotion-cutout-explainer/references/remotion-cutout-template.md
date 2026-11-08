# Template Lengkap Proyek Remotion Cutout Explainer

File ini berisi template dasar yang siap disalin untuk membuat proyek baru Remotion bergaya kliping kertas.

---

## 1. `package.json`
```json
{
  "name": "remotion-cutout-explainer-project",
  "version": "1.0.0",
  "private": true,
  "scripts": {
    "start": "remotion studio",
    "dev": "remotion studio",
    "build": "remotion render src/index.ts ExplainerShorts out/video-9x16.mp4",
    "prepare-assets": "python3 prepare_assets.py && python3 generate_sfx.py"
  },
  "dependencies": {
    "@remotion/cli": "^4.0.242",
    "react": "^18.3.1",
    "react-dom": "^18.3.1",
    "remotion": "^4.0.242"
  },
  "devDependencies": {
    "@types/react": "^18.3.3",
    "@types/react-dom": "^18.3.0",
    "typescript": "^5.5.3"
  }
}
```

---

## 2. `remotion.config.ts`
```typescript
import { Config } from '@remotion/cli/config';

Config.setVideoImageFormat('jpeg');
Config.setOverwriteOutput(true);
```

---

## 3. `src/Root.tsx`
```tsx
import React from 'react';
import { Composition } from 'remotion';
import { CutoutExplainerVideo } from './CutoutExplainer';

export const RemotionRoot: React.FC = () => {
  return (
    <>
      {/* 9:16 Vertical (Instagram Reels / Shorts / TikTok) */}
      <Composition
        id="ExplainerShorts"
        component={CutoutExplainerVideo}
        durationInFrames={1800} // 60 detik @ 30 fps
        fps={30}
        width={1080}
        height={1920}
      />
      {/* 16:9 Landscape (YouTube) */}
      <Composition
        id="ExplainerLandscape"
        component={CutoutExplainerVideo}
        durationInFrames={1800}
        fps={30}
        width={1920}
        height={1080}
      />
    </>
  );
};
```

---

## 4. `src/index.ts`
```typescript
import { registerRoot } from 'remotion';
import { RemotionRoot } from './Root';

registerRoot(RemotionRoot);
```
