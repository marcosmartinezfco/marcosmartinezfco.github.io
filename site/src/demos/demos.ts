/** Demos a lesson's page.mdx may use without importing them; the lesson page passes these to MDX. */
import Bayes from './Bayes.astro';
import BootstrapHistogram from './BootstrapHistogram.astro';
import BrokenStick from './BrokenStick.astro';
import Counting from './Counting.astro';
import DicePairs from './DicePairs.astro';
import Distributions from './Distributions.astro';
import GaltonBoard from './GaltonBoard.astro';
import Hats from './Hats.astro';
import LikelihoodCurve from './LikelihoodCurve.astro';
import LoadedDie from './LoadedDie.astro';
import LuckCeiling from './LuckCeiling.astro';
import MinimumVariance from './MinimumVariance.astro';
import PrincipalAxes from './PrincipalAxes.astro';
import RegressionLine from './RegressionLine.astro';
import RunningAverage from './RunningAverage.astro';
import SnoopingCurves from './SnoopingCurves.astro';
import Spread from './Spread.astro';
import Walk from './Walk.astro';

// Typed loosely: plain TypeScript cannot read `.astro` component types (only Astro's editor plugin can).
export const demos: Record<string, unknown> = {
	Bayes,
	BootstrapHistogram,
	BrokenStick,
	Counting,
	DicePairs,
	Distributions,
	GaltonBoard,
	Hats,
	LikelihoodCurve,
	LoadedDie,
	LuckCeiling,
	MinimumVariance,
	PrincipalAxes,
	RegressionLine,
	RunningAverage,
	SnoopingCurves,
	Spread,
	Walk,
};
