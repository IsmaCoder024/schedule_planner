import { bootstrapApplication } from '@angular/platform-browser';
import { appConfig } from './app/app.config';
import { App } from './app/app';

bootstrapApplication(App, appConfig)
  .catch((err) => console.error(err));


//   src/
// │
// ├── app/
// │   │
// │   ├── core/
// │   │   ├── services/
// │   │   │   ├── auth.service.ts
// │   │   │   └── api.service.ts
// │   │   │
// │   │   ├── guards/
// │   │   └── interceptors/
// │   │
// │   ├── shared/
// │   │   ├── components/
// │   │   ├── directives/
// │   │   └── pipes/
// │   │
// │   ├── features/
// │   │   ├── auth/
// │   │   │   ├── login/
// │   │   │   └── register/
// │   │   │
// │   │   ├── dashboard/
// │   │   │
// │   │   ├── tasks/
// │   │   │   ├── components/
// │   │   │   ├── services/
// │   │   │   └── models/
// │   │   │
// │   │   ├── schedules/
// │   │   │   ├── components/
// │   │   │   ├── services/
// │   │   │   └── models/
// │   │   │
// │   │   └── users/
// │   │
// │   ├── app.ts
// │   ├── app.html
// │   ├── app.css
// │   ├── app.config.ts
// │   └── app.routes.ts
// │
// ├── assets/
// ├── index.html
// ├── main.ts
// └── styles.css