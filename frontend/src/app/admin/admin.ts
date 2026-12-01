import { Component } from '@angular/core';

@Component({
  imports: [],
  selector: 'app-admin',
  styleUrl: './admin.css',
  templateUrl: './admin.html',
})
export class Admin {

  redirectToAdmin() {
    window.location.href = 'http://localhost:8000/api/admin/';
  }
}
