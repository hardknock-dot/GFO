export interface ThemePreset {
  key: string;
  name: string;
  primary: string;
  primaryHover: string;
  secondary: string;
  accent: string;
  accentSoft: string;
  background: string;
  surface: string;
  darkNeutral: string;
  text: string;
  border: string;
  sidebarColor: string;
  sidebarTextColor: string;
  sidebarTextMuted: string;
  sidebarActiveColor: string;
  sidebarHoverColor: string;
  sidebarBorderColor: string;
  statCard1Bg: string;
  statCard1Text: string;
  statCard2Bg: string;
  statCard2Text: string;
  statCard3Bg: string;
  statCard3Text: string;
  statCard4Bg: string;
  statCard4Text: string;
}

export const PREDEFINED_THEMES: Record<string, ThemePreset> = {
  lam: {
    key: 'lam',
    name: 'LAM Crimson',
    primary: '#C1121F',
    primaryHover: '#741B21',
    secondary: '#8DA7BE',
    accent: '#C1121F',
    accentSoft: '#FDEDEE',
    background: '#F4F5F7',
    surface: '#FDEDEE',
    darkNeutral: '#2B3D41',
    text: '#2B3D41',
    border: '#F0D6D8',
    sidebarColor: '#FDEDEE',
    sidebarTextColor: '#2B3D41',
    sidebarTextMuted: 'rgba(43, 61, 65, 0.7)',
    sidebarActiveColor: 'rgba(43, 61, 65, 0.12)',
    sidebarHoverColor: 'rgba(43, 61, 65, 0.06)',
    sidebarBorderColor: 'rgba(43, 61, 65, 0.12)',
    statCard1Bg: '#8DA7BE',
    statCard1Text: '#FFFFFF',
    statCard2Bg: '#C1121F',
    statCard2Text: '#FFFFFF',
    statCard3Bg: '#741B21',
    statCard3Text: '#FFFFFF',
    statCard4Bg: '#2B3D41',
    statCard4Text: '#FFFFFF',
  },
  axcelis: {
    key: 'axcelis',
    name: 'Axcelis Sky',
    primary: '#A2D2FF',
    primaryHover: '#88C0FA',
    secondary: '#CDB4DB',
    accent: '#FFAFCC',
    accentSoft: '#FFC8DD',
    background: '#F4F7FC',
    surface: '#FFFFFF',
    darkNeutral: '#BDE0FE',
    text: '#1E293B',
    border: '#E2E8F0',
    sidebarColor: '#BDE0FE',
    sidebarTextColor: '#1E293B',
    sidebarTextMuted: '#475569',
    sidebarActiveColor: 'rgba(255, 255, 255, 0.75)',
    sidebarHoverColor: 'rgba(255, 255, 255, 0.45)',
    sidebarBorderColor: 'rgba(162, 210, 255, 0.5)',
    statCard1Bg: '#BDE0FE',
    statCard1Text: '#1E293B',
    statCard2Bg: '#A2D2FF',
    statCard2Text: '#1E293B',
    statCard3Bg: '#FFAFCC',
    statCard3Text: '#1E293B',
    statCard4Bg: '#CDB4DB',
    statCard4Text: '#1E293B',
  },
  vishay: {
    key: 'vishay',
    name: 'Vishay Slate',
    primary: '#495867',
    primaryHover: '#741B21',
    secondary: '#899D78',
    accent: '#495867',
    accentSoft: '#E3D7FF',
    background: '#F4F5F7',
    surface: '#E3D7FF',
    darkNeutral: '#2B3D41',
    text: '#2B3D41',
    border: '#D8CEEE',
    sidebarColor: '#2B3D41',
    sidebarTextColor: '#FFFFFF',
    sidebarTextMuted: 'rgba(255, 255, 255, 0.75)',
    sidebarActiveColor: '#3E5358',
    sidebarHoverColor: 'rgba(255, 255, 255, 0.08)',
    sidebarBorderColor: 'rgba(255, 255, 255, 0.12)',
    statCard1Bg: '#E3D7FF',
    statCard1Text: '#2B3D41',
    statCard2Bg: '#899D78',
    statCard2Text: '#FFFFFF',
    statCard3Bg: '#495867',
    statCard3Text: '#FFFFFF',
    statCard4Bg: '#741B21',
    statCard4Text: '#FFFFFF',
  },
  default: {
    key: 'default',
    name: 'Forest Olive',
    primary: '#606C38',
    primaryHover: '#283618',
    secondary: '#606C38',
    accent: '#DDA15E',
    accentSoft: '#FEFAE0',
    background: '#F4F5F7',
    surface: '#FEFAE0',
    darkNeutral: '#283618',
    text: '#283618',
    border: '#E6E2C8',
    sidebarColor: '#283618',
    sidebarTextColor: '#FFFFFF',
    sidebarTextMuted: 'rgba(255, 255, 255, 0.75)',
    sidebarActiveColor: 'rgba(255, 255, 255, 0.15)',
    sidebarHoverColor: 'rgba(255, 255, 255, 0.08)',
    sidebarBorderColor: 'rgba(255, 255, 255, 0.12)',
    statCard1Bg: '#FEFAE0',
    statCard1Text: '#283618',
    statCard2Bg: '#606C38',
    statCard2Text: '#FFFFFF',
    statCard3Bg: '#DDA15E',
    statCard3Text: '#283618',
    statCard4Bg: '#BC6C25',
    statCard4Text: '#FFFFFF',
  },
  cobalt: {
    key: 'cobalt',
    name: 'Midnight Cobalt',
    primary: '#1D4ED8',
    primaryHover: '#1E40AF',
    secondary: '#06B6D4',
    accent: '#3B82F6',
    accentSoft: '#EFF6FF',
    background: '#F8FAFC',
    surface: '#EFF6FF',
    darkNeutral: '#0F172A',
    text: '#0F172A',
    border: '#BFDBFE',
    sidebarColor: '#0F172A',
    sidebarTextColor: '#FFFFFF',
    sidebarTextMuted: 'rgba(255, 255, 255, 0.75)',
    sidebarActiveColor: 'rgba(59, 130, 246, 0.25)',
    sidebarHoverColor: 'rgba(255, 255, 255, 0.08)',
    sidebarBorderColor: 'rgba(255, 255, 255, 0.12)',
    statCard1Bg: '#EFF6FF',
    statCard1Text: '#0F172A',
    statCard2Bg: '#1D4ED8',
    statCard2Text: '#FFFFFF',
    statCard3Bg: '#06B6D4',
    statCard3Text: '#FFFFFF',
    statCard4Bg: '#0F172A',
    statCard4Text: '#FFFFFF',
  },
  emerald: {
    key: 'emerald',
    name: 'Royal Emerald',
    primary: '#047857',
    primaryHover: '#065F46',
    secondary: '#10B981',
    accent: '#D97706',
    accentSoft: '#ECFDF5',
    background: '#F4FBF7',
    surface: '#ECFDF5',
    darkNeutral: '#064E3B',
    text: '#064E3B',
    border: '#A7F3D0',
    sidebarColor: '#064E3B',
    sidebarTextColor: '#FFFFFF',
    sidebarTextMuted: 'rgba(255, 255, 255, 0.75)',
    sidebarActiveColor: 'rgba(255, 255, 255, 0.15)',
    sidebarHoverColor: 'rgba(255, 255, 255, 0.08)',
    sidebarBorderColor: 'rgba(255, 255, 255, 0.12)',
    statCard1Bg: '#ECFDF5',
    statCard1Text: '#064E3B',
    statCard2Bg: '#047857',
    statCard2Text: '#FFFFFF',
    statCard3Bg: '#D97706',
    statCard3Text: '#FFFFFF',
    statCard4Bg: '#064E3B',
    statCard4Text: '#FFFFFF',
  },
  copper: {
    key: 'copper',
    name: 'Sunset Copper',
    primary: '#C2410C',
    primaryHover: '#9A3412',
    secondary: '#F59E0B',
    accent: '#EA580C',
    accentSoft: '#FFF7ED',
    background: '#FAFAF9',
    surface: '#FFF7ED',
    darkNeutral: '#1C1917',
    text: '#1C1917',
    border: '#FFEDD5',
    sidebarColor: '#1C1917',
    sidebarTextColor: '#FFFFFF',
    sidebarTextMuted: 'rgba(255, 255, 255, 0.75)',
    sidebarActiveColor: 'rgba(234, 88, 12, 0.25)',
    sidebarHoverColor: 'rgba(255, 255, 255, 0.08)',
    sidebarBorderColor: 'rgba(255, 255, 255, 0.12)',
    statCard1Bg: '#FFF7ED',
    statCard1Text: '#1C1917',
    statCard2Bg: '#C2410C',
    statCard2Text: '#FFFFFF',
    statCard3Bg: '#F59E0B',
    statCard3Text: '#1C1917',
    statCard4Bg: '#1C1917',
    statCard4Text: '#FFFFFF',
  },
  amethyst: {
    key: 'amethyst',
    name: 'Amethyst Violet',
    primary: '#7C3AED',
    primaryHover: '#6D28D9',
    secondary: '#EC4899',
    accent: '#8B5CF6',
    accentSoft: '#F5F3FF',
    background: '#FAF5FF',
    surface: '#F5F3FF',
    darkNeutral: '#3B0764',
    text: '#3B0764',
    border: '#DDD6FE',
    sidebarColor: '#3B0764',
    sidebarTextColor: '#FFFFFF',
    sidebarTextMuted: 'rgba(255, 255, 255, 0.75)',
    sidebarActiveColor: 'rgba(255, 255, 255, 0.18)',
    sidebarHoverColor: 'rgba(255, 255, 255, 0.08)',
    sidebarBorderColor: 'rgba(255, 255, 255, 0.12)',
    statCard1Bg: '#F5F3FF',
    statCard1Text: '#3B0764',
    statCard2Bg: '#7C3AED',
    statCard2Text: '#FFFFFF',
    statCard3Bg: '#EC4899',
    statCard3Text: '#FFFFFF',
    statCard4Bg: '#3B0764',
    statCard4Text: '#FFFFFF',
  },
};

export const FIELD_ENGINEER_THEME = {
  primary: '#6B9080',
  primaryHover: '#527364',
  secondary: '#A4C3B2',
  accentLight: '#CCE3DE',
  accentSoft: '#EAF4F4',
  background: '#F6FFF8',
  surface: '#EAF4F4',
  darkNeutral: '#253830',
  text: '#253830',
  border: '#CCE3DE',
  statCard1Bg: '#CCE3DE',
  statCard1Text: '#253830',
  statCard2Bg: '#6B9080',
  statCard2Text: '#FFFFFF',
  statCard3Bg: '#A4C3B2',
  statCard3Text: '#253830',
  statCard4Bg: '#527364',
  statCard4Text: '#FFFFFF',
};

const COMPANY_IDENTIFIER_THEME_MAP: Record<string, string> = {
  // UUIDs
  '11b9d863-b83c-4af3-8db5-b6e773f78235': 'lam',
  'f81bd16c-2f63-4818-a653-7486fe3f45ec': 'axcelis',
  '725584e5-1708-40b3-a1d6-3ffbdca21316': 'axcelis',
  '34d51cd0-fb63-4684-96a3-662477298678': 'vishay',
  'all-data': 'default',
  // Company codes / short names / names
  lam: 'lam',
  'lam research': 'lam',
  axcelis: 'axcelis',
  'axc(ccs)': 'axcelis',
  axc: 'axcelis',
  'axcelis(ccs)': 'axcelis',
  'axcelis(ion)': 'axcelis',
  'axcelis technologies(ion)': 'axcelis',
  'axcelis technologies': 'axcelis',
  vishay: 'vishay',
  'vishay semiconductor': 'vishay',
  all: 'default',
  'master all data': 'default',
};

/**
 * Resolve any theme key, company UUID, company code, or company name
 * to a canonical key in PREDEFINED_THEMES.
 */
export function resolveThemeKey(identifier?: string | null): string {
  if (!identifier) return 'default';
  const normalized = identifier.trim().toLowerCase();
  if (!normalized) return 'default';
  if (PREDEFINED_THEMES[normalized]) return normalized;
  return COMPANY_IDENTIFIER_THEME_MAP[normalized] || 'default';
}

export interface CompanyThemeLookup {
  theme_key?: string | null;
  company_id?: string | null;
  id?: string | null;
  code?: string | null;
  short_name?: string | null;
  name?: string | null;
  company_name?: string | null;
}

/**
 * Resolve the effective theme key for a company object, preferring an explicit
 * valid theme_key and otherwise falling back to UUID, company code, or name.
 */
export function resolveCompanyThemeKey(company?: CompanyThemeLookup | null): string {
  if (!company) return 'default';
  if (company.theme_key) {
    const normalizedKey = company.theme_key.trim().toLowerCase();
    if (PREDEFINED_THEMES[normalizedKey]) return normalizedKey;
  }

  const candidates = [
    company.company_id,
    company.id,
    company.code,
    company.short_name,
    company.name,
    company.company_name,
  ];
  for (const candidate of candidates) {
    const resolved = resolveThemeKey(candidate);
    if (resolved !== 'default') return resolved;
  }
  return 'default';
}

/**
 * Return the Company color token fields corresponding to a theme key or company identifier.
 */
export function getThemeCompanyColors(themeKeyOrIdentifier?: string | null) {
  const key = resolveThemeKey(themeKeyOrIdentifier);
  const preset = PREDEFINED_THEMES[key] || PREDEFINED_THEMES.default;
  const isLightPrimary = key === 'axcelis';
  return {
    theme_key: key,
    primaryColor: preset.primary,
    primaryHover: preset.primaryHover,
    secondaryColor: preset.secondary,
    accentColor: preset.accent,
    accentTransparent:
      key === 'lam'
        ? 'rgba(193, 18, 31, 0.15)'
        : key === 'axcelis'
          ? 'rgba(162, 210, 255, 0.2)'
          : key === 'vishay'
            ? 'rgba(73, 88, 103, 0.15)'
            : 'rgba(221, 161, 94, 0.15)',
    backgroundColor: preset.background,
    cardColor: preset.surface,
    sidebarColor: preset.sidebarColor,
    sidebarActiveColor: preset.sidebarActiveColor,
    textColor: preset.text,
    textMutedColor: preset.text,
    textSecondaryAccent: preset.secondary,
    textOnPrimary: isLightPrimary ? '#1E293B' : '#FFFFFF',
    textMainReverse: isLightPrimary ? '#1E293B' : '#FFFFFF',
    borderColor: preset.border,
  };
}

export function applyThemePreset(themeKey?: string | null) {
  let isEngineer = false;
  try {
    const savedUser = localStorage.getItem('ormp_user');
    if (savedUser) {
      const parsed = JSON.parse(savedUser);
      if (parsed.role === 'Field Engineer' || parsed.role === 'Engineer') {
        isEngineer = true;
      }
    }
  } catch (_e) {}

  if (isEngineer) {
    applyEngineerTheme();
    return;
  }

  const key = resolveThemeKey(themeKey);
  const theme = PREDEFINED_THEMES[key] || PREDEFINED_THEMES.default;
  const root = document.documentElement;

  // Requirement 10 recommended CSS variables
  root.style.setProperty('--primary-color', theme.primary);
  root.style.setProperty('--primary-hover', theme.primaryHover);
  root.style.setProperty('--secondary-color', theme.secondary);
  root.style.setProperty('--accent-color', theme.accent);
  root.style.setProperty('--accent-soft', theme.accentSoft);
  root.style.setProperty('--background-color', theme.background);
  root.style.setProperty('--surface-color', theme.surface);
  root.style.setProperty('--dark-neutral', theme.darkNeutral);
  root.style.setProperty('--text-color', theme.text);
  root.style.setProperty('--border-color', theme.border);

  // Existing alias variables
  root.style.setProperty('--color-primary', theme.primary);
  root.style.setProperty('--color-primary-hover', theme.primaryHover);
  root.style.setProperty('--color-secondary', theme.secondary);
  root.style.setProperty('--color-accent', theme.accent);
  root.style.setProperty('--color-accent-soft', theme.accentSoft);
  root.style.setProperty('--color-bg', theme.background);
  root.style.setProperty('--color-card', theme.surface);
  root.style.setProperty('--color-dark-neutral', theme.darkNeutral);
  root.style.setProperty('--color-text', theme.text);
  root.style.setProperty('--color-text-primary', theme.text);
  root.style.setProperty('--color-border', theme.border);

  // Sidebar CSS variables matching previous template colors
  root.style.setProperty('--color-sidebar', theme.sidebarColor);
  root.style.setProperty('--color-sidebar-text', theme.sidebarTextColor);
  root.style.setProperty('--color-sidebar-text-muted', theme.sidebarTextMuted);
  root.style.setProperty('--color-sidebar-active', theme.sidebarActiveColor);
  root.style.setProperty('--color-sidebar-hover', theme.sidebarHoverColor);
  root.style.setProperty('--color-sidebar-border', theme.sidebarBorderColor);

  // Stat Card CSS variables matching previous template colors
  root.style.setProperty('--color-stat-1-bg', theme.statCard1Bg);
  root.style.setProperty('--color-stat-1-text', theme.statCard1Text);
  root.style.setProperty('--color-stat-2-bg', theme.statCard2Bg);
  root.style.setProperty('--color-stat-2-text', theme.statCard2Text);
  root.style.setProperty('--color-stat-3-bg', theme.statCard3Bg);
  root.style.setProperty('--color-stat-3-text', theme.statCard3Text);
  root.style.setProperty('--color-stat-4-bg', theme.statCard4Bg);
  root.style.setProperty('--color-stat-4-text', theme.statCard4Text);
}

export function applyEngineerTheme() {
  const root = document.documentElement;
  const theme = FIELD_ENGINEER_THEME;

  root.style.setProperty('--primary-color', theme.primary);
  root.style.setProperty('--primary-hover', theme.primaryHover);
  root.style.setProperty('--secondary-color', theme.secondary);
  root.style.setProperty('--accent-color', theme.primary);
  root.style.setProperty('--accent-soft', theme.accentSoft);
  root.style.setProperty('--background-color', theme.background);
  root.style.setProperty('--surface-color', theme.surface);
  root.style.setProperty('--dark-neutral', theme.darkNeutral);
  root.style.setProperty('--text-color', theme.text);
  root.style.setProperty('--border-color', theme.border);

  root.style.setProperty('--color-primary', theme.primary);
  root.style.setProperty('--color-primary-hover', theme.primaryHover);
  root.style.setProperty('--color-secondary', theme.secondary);
  root.style.setProperty('--color-accent', theme.primary);
  root.style.setProperty('--color-accent-soft', theme.accentSoft);
  root.style.setProperty('--color-bg', theme.background);
  root.style.setProperty('--color-card', theme.surface);
  root.style.setProperty('--color-sidebar', theme.primary);
  root.style.setProperty('--color-dark-neutral', theme.darkNeutral);
  root.style.setProperty('--color-text', theme.text);
  root.style.setProperty('--color-text-primary', theme.text);
  root.style.setProperty('--color-border', theme.border);

  root.style.setProperty('--color-stat-1-bg', theme.statCard1Bg);
  root.style.setProperty('--color-stat-1-text', theme.statCard1Text);
  root.style.setProperty('--color-stat-2-bg', theme.statCard2Bg);
  root.style.setProperty('--color-stat-2-text', theme.statCard2Text);
  root.style.setProperty('--color-stat-3-bg', theme.statCard3Bg);
  root.style.setProperty('--color-stat-3-text', theme.statCard3Text);
  root.style.setProperty('--color-stat-4-bg', theme.statCard4Bg);
  root.style.setProperty('--color-stat-4-text', theme.statCard4Text);
}


// Backwards compatibility interface & constants
export interface CompanyTheme {
  id: string;
  name: string;
  primary: string;
  primaryColor: string;
  primaryHover: string;
  secondary: string;
  secondaryColor: string;
  accent: string;
  accentColor: string;
  accentSoft: string;
  darkAccent: string;
  darkNeutral: string;
  backgroundColor: string;
  cardColor: string;
  sidebarColor: string;
  sidebarActiveColor: string;
  sidebarTextColor: string;
  sidebarTextMuted: string;
  sidebarBorderColor: string;
  sidebarHoverColor: string;
  textColor: string;
  textMutedColor: string;
  textSecondaryAccent: string;
  borderColor: string;
  statCard1Bg: string;
  statCard1Text: string;
  statCard2Bg: string;
  statCard2Text: string;
  statCard3Bg: string;
  statCard3Text: string;
  statCard4Bg: string;
  statCard4Text: string;
}

function presetToCompanyTheme(preset: ThemePreset, id: string): CompanyTheme {
  return {
    id,
    name: preset.name,
    primary: preset.primary,
    primaryColor: preset.primary,
    primaryHover: preset.primaryHover,
    secondary: preset.secondary,
    secondaryColor: preset.secondary,
    accent: preset.accent,
    accentColor: preset.accent,
    accentSoft: preset.accentSoft,
    darkAccent: preset.primaryHover,
    darkNeutral: preset.darkNeutral,
    backgroundColor: preset.background,
    cardColor: preset.surface,
    sidebarColor: preset.sidebarColor,
    sidebarActiveColor: preset.sidebarActiveColor,
    sidebarTextColor: preset.sidebarTextColor,
    sidebarTextMuted: preset.sidebarTextMuted,
    sidebarBorderColor: preset.sidebarBorderColor,
    sidebarHoverColor: preset.sidebarHoverColor,
    textColor: preset.text,
    textMutedColor: preset.text,
    textSecondaryAccent: preset.secondary,
    borderColor: preset.border,
    statCard1Bg: preset.statCard1Bg,
    statCard1Text: preset.statCard1Text,
    statCard2Bg: preset.statCard2Bg,
    statCard2Text: preset.statCard2Text,
    statCard3Bg: preset.statCard3Bg,
    statCard3Text: preset.statCard3Text,
    statCard4Bg: preset.statCard4Bg,
    statCard4Text: preset.statCard4Text,
  };
}

export const DEFAULT_THEME = presetToCompanyTheme(PREDEFINED_THEMES.default, 'default');
export const LAM_THEME = presetToCompanyTheme(PREDEFINED_THEMES.lam, '11b9d863-b83c-4af3-8db5-b6e773f78235');
export const AXCELIS_THEME = presetToCompanyTheme(PREDEFINED_THEMES.axcelis, 'f81bd16c-2f63-4818-a653-7486fe3f45ec');
export const AXCELIS_CCS_THEME = presetToCompanyTheme(PREDEFINED_THEMES.axcelis, '725584e5-1708-40b3-a1d6-3ffbdca21316');
export const VISHAY_THEME = presetToCompanyTheme(PREDEFINED_THEMES.vishay, '34d51cd0-fb63-4684-96a3-662477298678');

export const COMPANY_THEMES: Record<string, CompanyTheme> = {
  '11b9d863-b83c-4af3-8db5-b6e773f78235': LAM_THEME,
  'f81bd16c-2f63-4818-a653-7486fe3f45ec': AXCELIS_THEME,
  '725584e5-1708-40b3-a1d6-3ffbdca21316': AXCELIS_CCS_THEME,
  '34d51cd0-fb63-4684-96a3-662477298678': VISHAY_THEME,
};

export function getCompanyTheme(identifier?: string | null): CompanyTheme {
  if (!identifier) return DEFAULT_THEME;
  const trimmed = identifier.trim().toLowerCase();
  if (trimmed === '11b9d863-b83c-4af3-8db5-b6e773f78235' || trimmed === 'lam' || trimmed === 'lam research') {
    return LAM_THEME;
  }
  if (trimmed === '725584e5-1708-40b3-a1d6-3ffbdca21316' || trimmed === 'axc(ccs)' || trimmed === 'axcelis(ccs)') {
    return AXCELIS_CCS_THEME;
  }
  if (
    trimmed === 'f81bd16c-2f63-4818-a653-7486fe3f45ec' ||
    trimmed === 'axcelis' ||
    trimmed === 'axc' ||
    trimmed === 'axcelis(ion)' ||
    trimmed === 'axcelis technologies(ion)' ||
    trimmed === 'axcelis technologies'
  ) {
    return AXCELIS_THEME;
  }
  if (trimmed === '34d51cd0-fb63-4684-96a3-662477298678' || trimmed === 'vishay' || trimmed === 'vishay semiconductor') {
    return VISHAY_THEME;
  }
  if (PREDEFINED_THEMES[trimmed]) return presetToCompanyTheme(PREDEFINED_THEMES[trimmed], trimmed);
  if (COMPANY_THEMES[identifier]) return COMPANY_THEMES[identifier];
  if (COMPANY_THEMES[trimmed]) return COMPANY_THEMES[trimmed];
  const resolvedKey = resolveThemeKey(trimmed);
  if (PREDEFINED_THEMES[resolvedKey]) return presetToCompanyTheme(PREDEFINED_THEMES[resolvedKey], resolvedKey);
  return DEFAULT_THEME;
}




