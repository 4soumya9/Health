import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { VitalInput, PatientRiskOutput } from '../models/patient.model';

@Injectable({
  providedIn: 'root'
})
export class ApiService {
  private apiUrl = 'http://127.0.0.1:8001/api/vitals/';

  constructor(private http: HttpClient) {}

  submitVitals(vitals: VitalInput[]): Observable<PatientRiskOutput[]> {
    return this.http.post<PatientRiskOutput[]>(this.apiUrl, vitals);
  }

  getPatientState(): Observable<{[key: string]: VitalInput}> {
    return this.http.get<{[key: string]: VitalInput}>(`${this.apiUrl}state`);
  }

  getVitalsHistory(): Observable<VitalInput[]> {
    return this.http.get<VitalInput[]>(`${this.apiUrl}history`);
  }
}

