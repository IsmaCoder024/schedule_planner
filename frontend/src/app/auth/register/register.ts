import { CommonModule } from '@angular/common';
import { Component, inject } from '@angular/core';
import { FormControl, FormGroup, ReactiveFormsModule, Validators } from '@angular/forms';
import { finalize } from 'rxjs';
import { Api } from '../../services/api.service';
import { error } from 'console';

@Component({
  imports: [CommonModule, ReactiveFormsModule],
  selector: 'app-register',
  standalone: true,
  styleUrl: './register.css',
  templateUrl: './register.html',
})
export class Register {
  private api = inject(Api);
  isSubmitting = false;
  errorMessage = '';
  successMessage = '';

  registerForm = new FormGroup({
    first_name: new FormControl('', Validators.required),
    last_name: new FormControl('', Validators.required),
    email: new FormControl('', [Validators.required, Validators.email]),
    phone: new FormControl('', Validators.required),
    username: new FormControl('', Validators.required),
    date_of_birth: new FormControl('', Validators.required),
    theme: new FormControl('light', Validators.required),
    timezone: new FormControl('EAT', Validators.required),
    password: new FormControl('', Validators.required),
    confirm_password: new FormControl('', Validators.required),
  });

  onSubmit(): void {
    if (this.registerForm.invalid || this.isSubmitting) {
      this.registerForm.markAllAsTouched();
      return;
    }
     
    this.isSubmitting = true;
    this.errorMessage = '';
    this.successMessage = '';

    const mutation = `
      mutation CreateAccount($input: RegisterInput!) {
        createAccount(input: $input) {
          success
          message
          errors
        }
      }
    `;

    const { confirm_password, ...registerData } = this.registerForm.getRawValue();

    const input = {
      firstName: registerData.first_name,
      lastName: registerData.last_name,
      email: registerData.email,
      phone: registerData.phone,
      username: registerData.username,
      dateOfBirth: registerData.date_of_birth,
      theme: registerData.theme,
      timezone: registerData.timezone,
      password: registerData.password,
    };

    console.log(input.email);
    
    this.api.graphql<{
      createAccount: { success: boolean; message: string; errors: string[] };
    }>(mutation, { input }).subscribe({
      next: ({ data, errors }) => {
        if (errors?.length || !data?.createAccount.success) {
          this.errorMessage =
            errors?.map(error => error.message).join(', ') ||
            data?.createAccount.errors.join(', ') ||
            data?.createAccount.message ||
            'Registration failed.';
          return;
        }

        console.log(input.email);

        this.successMessage = data.createAccount.message;

        

      },

      error: error =>{
        console.error('Registration failed:' , error);
        this.errorMessage = error;
      }
    })
  }
}
