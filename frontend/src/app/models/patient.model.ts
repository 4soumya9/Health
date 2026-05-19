export interface VitalInput {
  patient: string;
  heart_rate?: number;
  oxygen?: number;
  temperature?: number;
}

export interface PatientRiskOutput {
  patient: string;
  risk: 'High' | 'Medium' | 'Low';
  score: number;
  reasons: string[];
  heart_rate?: number;
  oxygen?: number;
  temperature?: number;
}
