/** Box that a plot's data are stretched into. */
export interface PlotBox {
	width: number;
	height: number;
	yMin: number;
	yMax: number;
}

/** SVG path through `values`, spread evenly along the width and scaled between yMin and yMax. */
export function linePath(values: number[], box: PlotBox): string {
	const last = Math.max(values.length - 1, 1);
	return values
		.map((value, index) => {
			const x = (index / last) * box.width;
			const y = ((box.yMax - value) / (box.yMax - box.yMin)) * box.height;
			return `${index === 0 ? 'M' : 'L'}${x.toFixed(1)},${y.toFixed(1)}`;
		})
		.join('');
}
