/** Demos a lesson's page.mdx may use without importing them; the lesson page passes these to MDX. */
import BrokenStick from './BrokenStick.astro';
import LoadedDie from './LoadedDie.astro';
import RunningAverage from './RunningAverage.astro';

// Typed loosely: plain TypeScript cannot read `.astro` component types (only Astro's editor plugin can).
export const demos: Record<string, unknown> = { BrokenStick, LoadedDie, RunningAverage };
