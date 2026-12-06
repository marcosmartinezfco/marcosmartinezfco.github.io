/** The page served at the URL of a moved lesson: a meta refresh, as GitHub Pages has no redirect rules. */
export function redirectPage(path: string, site: string): string {
	return `<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>This page has moved</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="${site}${path}">
<meta http-equiv="refresh" content="0; url=${path}">
</head>
<body>
<p>This lesson has moved: <a href="${path}">continue to the new page</a>.</p>
</body>
</html>
`;
}
