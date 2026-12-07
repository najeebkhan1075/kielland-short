import React from "react";
import { Composition } from "remotion";
import { KiellandShort, KIELLAND_FRAMES } from "./videos/kielland/Bridge";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="KiellandShort" component={KiellandShort} durationInFrames={KIELLAND_FRAMES} fps={30} width={1080} height={1920} />
  </>
);
