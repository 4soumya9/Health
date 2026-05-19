import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { MatTableModule } from '@angular/material/table';
import { MatCardModule } from '@angular/material/card';
import { MatButtonModule } from '@angular/material/button';
import { MatIconModule } from '@angular/material/icon';
import { MatChipsModule } from '@angular/material/chips';
import { MatInputModule } from '@angular/material/input';
import { MatFormFieldModule } from '@angular/material/form-field';
import { MatToolbarModule } from '@angular/material/toolbar';
import { MatSnackBarModule, MatSnackBar } from '@angular/material/snack-bar';

import { ApiService } from './services/api.service';
import { VitalInput, PatientRiskOutput } from './models/patient.model';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [
    CommonModule,
    FormsModule,
    MatTableModule,
    MatCardModule,
    MatButtonModule,
    MatIconModule,
    MatChipsModule,
    MatInputModule,
    MatFormFieldModule,
    MatToolbarModule,
    MatSnackBarModule
  ],
  templateUrl: './app.component.html',
  styleUrls: ['./app.component.css']
})
export class AppComponent implements OnInit {
  title = 'Healthcare Patient Risk Monitor';
  
  vitalsInputText: string = '[\n  {\n    "patient": "P1",\n    "heart_rate": 130,\n    "oxygen": 88,\n    "temperature": 102\n  },\n  {\n    "patient": "P2",\n    "heart_rate": 78,\n    "oxygen": 98,\n    "temperature": 98.6\n  }\n]';
  
  riskData: PatientRiskOutput[] = [];
  displayedColumns: string[] = ['patient', 'vitals', 'risk', 'reasons'];
  isLoading = false;

  constructor(private apiService: ApiService, private snackBar: MatSnackBar) {}

  ngOnInit() {
    this.submitVitals();
  }

  submitVitals() {
    try {
      const parsedData: VitalInput[] = JSON.parse(this.vitalsInputText);
      this.isLoading = true;
      this.apiService.submitVitals(parsedData).subscribe({
        next: (data) => {
          this.riskData = data;
          this.isLoading = false;
        },
        error: (err) => {
          console.error(err);
          this.showError('Error submitting vitals. Ensure backend is running.');
          this.isLoading = false;
        }
      });
    } catch (e) {
      this.showError('Invalid JSON format.');
    }
  }

  showError(message: string) {
    this.snackBar.open(message, 'Close', { duration: 3000 });
  }

  getRiskColor(risk: string): string {
    switch (risk) {
      case 'High': return 'warn';
      case 'Medium': return 'accent';
      default: return 'primary';
    }
  }
}
