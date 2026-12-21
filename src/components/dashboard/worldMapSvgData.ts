import worldMapSvg from '../../../worldIndiaHigh (1).svg?raw';

export interface CountrySvgPath {
  id?: string;
  name?: string;
  cls?: string;
  d: string;
}

// The supplied amCharts SVG is the single geographical source of truth.
export const WORLD_MAP_VIEWBOX = '-2 17.68 964 924.64';
export const WORLD_MAP_CENTER = { x: 480, y: 480 };

function getAttribute(attributes: string, name: string): string | undefined {
  const match = attributes.match(new RegExp(`\\b${name}\\s*=\\s*["']([^"']*)["']`, 'i'));
  return match?.[1];
}

function parseCountryPaths(svg: string): CountrySvgPath[] {
  const paths: CountrySvgPath[] = [];
  const pathPattern = /<path\b([^>]*?)\/?>(?:\s*<\/path>)?/gis;

  for (const match of svg.matchAll(pathPattern)) {
    const attributes = match[1];
    const d = getAttribute(attributes, 'd');
    if (!d) continue;

    paths.push({
      id: getAttribute(attributes, 'id'),
      name: getAttribute(attributes, 'data-name'),
      cls: getAttribute(attributes, 'class'),
      d,
    });
  }

  return paths;
}

export const WORLD_MAP_PATHS: CountrySvgPath[] = parseCountryPaths(worldMapSvg);
