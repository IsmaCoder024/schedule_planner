import { Routes } from '@angular/router';
import { Register } from './auth/register/register';
import { Login } from './auth/login/login';
import { Admin } from './admin/admin';

export const routes: Routes = [
    {
        path: 'register',
        component: Register
    },

    {
        path: 'login',
        component: Login
    },

    {
        path: 'admin',
        component: Admin,
    }
];
