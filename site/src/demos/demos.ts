/** Demos a lesson's page.mdx may use without importing them; the lesson page passes these to MDX. */
import BootstrapHistogram from './BootstrapHistogram.astro';
import BrokenStick from './BrokenStick.astro';
import GaltonBoard from './GaltonBoard.astro';
import LikelihoodCurve from './LikelihoodCurve.astro';
import LoadedDie from './LoadedDie.astro';
import LuckCeiling from './LuckCeiling.astro';
import MinimumVariance from './MinimumVariance.astro';
import PrincipalAxes from './PrincipalAxes.astro';
import RegressionLine from './RegressionLine.astro';
import RunningAverage from './RunningAverage.astro';
import SnoopingCurves from './SnoopingCurves.astro';

// Typed loosely: plain TypeScript cannot read `.astro` component types (only Astro's editor plugin can).
export const demos: Record<string, unknown> = {
	BootstrapHistogram,
	BrokenStick,
	GaltonBoard,
	LikelihoodCurve,
	LoadedDie,
	LuckCeiling,
	MinimumVariance,
	PrincipalAxes,
	RegressionLine,
	RunningAverage,
	SnoopingCurves,
};
