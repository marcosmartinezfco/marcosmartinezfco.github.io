// Lint rules from openspec/specs/code-quality. Change them only through that spec.
import js from '@eslint/js';
import eslintComments from '@eslint-community/eslint-plugin-eslint-comments/configs';
import { defineConfig } from 'eslint/config';
import astro from 'eslint-plugin-astro';
import tailwind from 'eslint-plugin-better-tailwindcss';
import simpleImportSort from 'eslint-plugin-simple-import-sort';
import globals from 'globals';
import tseslint from 'typescript-eslint';

const allowDefaultExport = ['src/pages/**', '*.config.{js,mjs,ts}'];

export default defineConfig(
	{ ignores: ['dist/', '.astro/', 'node_modules/'] },
	js.configs.recommended,
	tseslint.configs.strictTypeChecked,
	tseslint.configs.stylisticTypeChecked,
	astro.configs.recommended,
	eslintComments.recommended,
	{
		languageOptions: {
			globals: globals.node,
			parserOptions: { projectService: true, extraFileExtensions: ['.astro'] },
		},
		plugins: { 'simple-import-sort': simpleImportSort, 'better-tailwindcss': tailwind },
		settings: { 'better-tailwindcss': { entryPoint: 'src/styles/global.css' } },
		rules: {
			// Size and complexity limits
			complexity: ['error', 10],
			'max-depth': ['error', 3],
			'@typescript-eslint/max-params': ['error', { max: 3 }],
			'max-lines-per-function': ['error', { max: 60, skipBlankLines: true, skipComments: true }],
			'max-lines': ['error', { max: 300, skipBlankLines: true, skipComments: true }],
			// House rules
			'no-console': 'error',
			'simple-import-sort/imports': 'error',
			'simple-import-sort/exports': 'error',
			'no-restricted-syntax': [
				'error',
				{ selector: 'ExportDefaultDeclaration', message: 'Use named exports.' },
				{ selector: 'ExportAllDeclaration', message: 'No barrel files: import from the module itself.' },
				{
					selector: 'ExportNamedDeclaration[source]',
					message: 'No barrel files: import from the module itself.',
				},
			],
			'@eslint-community/eslint-comments/require-description': 'error',
			'@eslint-community/eslint-comments/no-unlimited-disable': 'error',
			// Tailwind: only real classes, no arbitrary values, no duplicates or conflicts
			'better-tailwindcss/no-unknown-classes': 'error',
			'better-tailwindcss/no-duplicate-classes': 'error',
			'better-tailwindcss/no-conflicting-classes': 'error',
			'better-tailwindcss/no-restricted-classes': [
				'error',
				{
					restrict: [{ pattern: '\\[.*\\]', message: 'No arbitrary values: add a design token instead.' }],
				},
			],
		},
	},
	{
		files: ['**/*.astro'],
		languageOptions: { parserOptions: { projectService: false, project: true } },
		// astro-eslint-parser cannot type template markup, so a `.map()` returning elements reads as `error`.
		rules: { '@typescript-eslint/no-unsafe-return': 'off' },
	},
	{
		files: allowDefaultExport,
		rules: { 'no-restricted-syntax': 'off' },
	},
	{
		files: ['**/*.test.ts'],
		rules: { 'max-lines-per-function': 'off', 'max-lines': 'off' },
	},
	{
		files: ['**/*.{js,mjs}'],
		extends: [tseslint.configs.disableTypeChecked],
	},
);
