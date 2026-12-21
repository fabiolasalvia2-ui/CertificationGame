import catalogJson from '../../content/certifications_catalog.json';
import { CertificationProvider, CertificationScenarioId } from '../types/quiz';

export interface PlannedScenarioDomain {
  sectionNumber: number;
  title: string;
  weightLabel: string;
  topics: string[];
}

export interface PlannedScenarioIsland {
  islandNumber: number;
  name: string;
  bossName: string;
  focus: string;
}

export interface CertificationProviderInfo {
  id: CertificationProvider;
  label: string;
  shortLabel: string;
  accentHex: string;
  tagline: string;
}

export interface CertificationScenarioInfo {
  id: CertificationScenarioId;
  provider: CertificationProvider;
  providerLabel: string;
  code: string;
  title: string;
  shortTitle: string;
  tier: 'Foundational' | 'Associate' | 'Professional';
  status: 'active' | 'under_construction';
  masterTitle: string;
  accentHex: string;
  badgeBgClass: string;
  packFile: string;
  officialUrl: string;
  examFormatLabel: string;
  examGuideVersion: string;
  questionCountLabel: string;
  islandsCount: number;
  tagline: string;
  description: string;
  domains: PlannedScenarioDomain[];
  plannedIslands: PlannedScenarioIsland[];
}

export const CERTIFICATION_PROVIDERS: CertificationProviderInfo[] =
  catalogJson.providers as CertificationProviderInfo[];

export const CERTIFICATION_SCENARIOS: CertificationScenarioInfo[] =
  catalogJson.certifications as CertificationScenarioInfo[];

export const SCENARIO_BY_ID: Record<CertificationScenarioId, CertificationScenarioInfo> =
  CERTIFICATION_SCENARIOS.reduce((acc, item) => {
    acc[item.id] = item;
    return acc;
  }, {} as Record<CertificationScenarioId, CertificationScenarioInfo>);
