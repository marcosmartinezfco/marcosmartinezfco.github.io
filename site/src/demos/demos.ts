/** Demos a lesson's page.mdx may use without importing them; the lesson page passes these to MDX. */
import Ar1Series from './Ar1Series.astro';
import Bayes from './Bayes.astro';
import BestOfMany from './BestOfMany.astro';
import BetaAlpha from './BetaAlpha.astro';
import BootstrapHistogram from './BootstrapHistogram.astro';
import BrokenStick from './BrokenStick.astro';
import CalibrationCurve from './CalibrationCurve.astro';
import CostDrag from './CostDrag.astro';
import Counting from './Counting.astro';
import DicePairs from './DicePairs.astro';
import Distributions from './Distributions.astro';
import GaltonBoard from './GaltonBoard.astro';
import Hats from './Hats.astro';
import KellyPaths from './KellyPaths.astro';
import LikelihoodCurve from './LikelihoodCurve.astro';
import LoadedDie from './LoadedDie.astro';
import LookAhead from './LookAhead.astro';
import LuckBand from './LuckBand.astro';
import LuckCeiling from './LuckCeiling.astro';
import MinimumVariance from './MinimumVariance.astro';
import MockRound from './MockRound.astro';
import PrincipalAxes from './PrincipalAxes.astro';
import RegressionLine from './RegressionLine.astro';
import RunningAverage from './RunningAverage.astro';
import SignalPitch from './SignalPitch.astro';
import SnoopingCurves from './SnoopingCurves.astro';
import Spread from './Spread.astro';
import Walk from './Walk.astro';
import WalkForward from './WalkForward.astro';

// Typed loosely: plain TypeScript cannot read `.astro` component types (only Astro's editor plugin can).
export const demos: Record<string, unknown> = {
	Ar1Series,
	Bayes,
	BestOfMany,
	BetaAlpha,
	BootstrapHistogram,
	BrokenStick,
	CalibrationCurve,
	CostDrag,
	Counting,
	DicePairs,
	Distributions,
	GaltonBoard,
	Hats,
	KellyPaths,
	LikelihoodCurve,
	LoadedDie,
	LookAhead,
	LuckBand,
	LuckCeiling,
	MinimumVariance,
	MockRound,
	PrincipalAxes,
	RegressionLine,
	RunningAverage,
	SignalPitch,
	SnoopingCurves,
	Spread,
	Walk,
	WalkForward,
};
