import { CommonModule } from '@angular/common';
import { HttpErrorResponse } from '@angular/common/http';
import { Component, inject } from '@angular/core';
import { FormControl, FormGroup, ReactiveFormsModule, Validators } from '@angular/forms';
import { firstValueFrom } from 'rxjs';
import { Api } from '../../services/api.service';

@Component({
  imports: [CommonModule, ReactiveFormsModule],
  selector: 'app-login',
  standalone: true,
  styleUrl: './login.css',
  templateUrl: './login.html',
})
export class Login {
  private api = inject(Api);
  isSubmitting = false;
  errorMessage = '';
  successMessage = '';

  loginForm = new FormGroup({
    username: new FormControl('', Validators.required),
    password: new FormControl('', Validators.required),
  });


  async onSubmit(): Promise<void> {
    if (this.loginForm.invalid || this.isSubmitting) {
      this.loginForm.markAllAsTouched();
      return;
    }

    this.isSubmitting = true;
    this.errorMessage = '';
    this.successMessage = '';

    const { username, password } = this.loginForm.getRawValue();

    console.log(username);

    try {
      const response = await firstValueFrom(
        this.api.post<{ message: string; user: { username: string } }>(
          'accounts/login/',
          { username, password },
        ),
      );
      this.successMessage = `Welcome, ${response.user.username}`;
    } catch (error) {
      this.errorMessage =
        error instanceof HttpErrorResponse
          ? error.error?.message ?? 'Login failed.'
          : 'An unexpected error occurred.';

          
        console.error('Failed:' , error);
      

    } finally {
      this.isSubmitting = false;
    }
  }
}
