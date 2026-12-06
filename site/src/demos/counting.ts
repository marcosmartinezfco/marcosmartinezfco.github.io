/** n × (n-1) × … × 1, exact for any n. */
export function factorial(n: number): bigint {
	let result = 1n;
	for (let factor = 2; factor <= n; factor++) result *= BigInt(factor);
	return result;
}

/** Ways to pick k of n distinct things when the order matters. */
export function permutations(n: number, k: number): bigint {
	if (k < 0 || k > n) return 0n;
	return factorial(n) / factorial(n - k);
}

/** Ways to pick k of n distinct things when the order does not matter. */
export function combinations(n: number, k: number): bigint {
	if (k < 0 || k > n) return 0n;
	return permutations(n, k) / factorial(k);
}

/** Ways to share `items` identical items among `people` people (stars and bars). */
export function starsAndBars(items: number, people: number): bigint {
	return combinations(items + people - 1, items);
}

/** 5-card hands that are a full house: a rank for the three, a rank for the pair, then the suits. */
export function fullHouses(): bigint {
	return 13n * combinations(4, 3) * 12n * combinations(4, 2);
}

/** All the counts the demo shows for a given n and k. */
export function countsFor(n: number, k: number): { ordered: bigint; unordered: bigint; shared: bigint } {
	return { ordered: permutations(n, k), unordered: combinations(n, k), shared: starsAndBars(k, n) };
}
