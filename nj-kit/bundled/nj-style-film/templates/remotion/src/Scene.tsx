// Data-driven template: rows (props.json) in, frames out. One composition per
// tagged scene. House face is a local @font-face, never a CDN font.
import {AbsoluteFill} from "remotion";

export const SceneComposition: React.FC<{title?: string}> = ({title}) => (
  <AbsoluteFill className="items-center justify-center bg-transparent">
    <style>{`
      @font-face {
        font-family: 'NJ Sans';
        src: url('./fonts/NJSans-Bold.woff2') format('woff2');
        font-weight: 700;
      }
    `}</style>
    <h1 style={{fontFamily: "NJ Sans", fontSize: 96, color: "#fff"}}>{title}</h1>
  </AbsoluteFill>
);
