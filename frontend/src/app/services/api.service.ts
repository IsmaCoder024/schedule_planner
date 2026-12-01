
import { DOCUMENT } from '@angular/common';
import { Injectable, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { map, Observable, switchMap } from 'rxjs';

@Injectable({ providedIn: 'root' })
export class Api {
    private http = inject(HttpClient);
    private document = inject(DOCUMENT);

    private apiUrl = 'http://localhost:8000/api';

    private getCsrfToken(): Observable<string> {
        return this.http.get<void>(`${this.apiUrl}/csrf/`, {
            withCredentials: true,
        }).pipe(
            map(() => {
                const csrfCookie = this.document.cookie
                    .split(';')
                    .map(cookie => cookie.trim())
                    .find(cookie => cookie.startsWith('csrftoken='));
                const token = csrfCookie?.slice('csrftoken='.length);

                if (!token) {
                    throw new Error('Django did not set the csrftoken cookie.');
                }

                return decodeURIComponent(token);
            }),
        );
    }

    getUsers() {
        return this.http.get(`${this.apiUrl}/users/`, {
            withCredentials: true,
        });
    }

    graphql<T>(query: string, variables: Record<string, unknown>) {
        return this.getCsrfToken().pipe(
            switchMap(csrfToken =>
                this.http.post<{ data?: T; errors?: { message: string }[] }>(
                    `${this.apiUrl}/graphql`,
                    { query, variables },
                    {
                        withCredentials: true,
                        headers: { 'X-CSRFToken': csrfToken },
                    },
                ),
            ),
        );
    }

    get<T>(endpoint: string): Observable<T> {
        return this.http.get<T>(`${this.apiUrl}/${endpoint}`, {
            withCredentials: true,
        });
    }

    post<T>(endpoint: string, data: unknown): Observable<T> {
        return this.getCsrfToken().pipe(
            switchMap(csrfToken => this.http.post<T>(
                `${this.apiUrl}/${endpoint}`,
                data,
                {
                    withCredentials: true,
                    headers: { 'X-CSRFToken': csrfToken },
                },
            )),
        );
    }
}
