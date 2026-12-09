# Architecture

SkillForge uses a modular Django monolith. Each domain has its own app, model layer, URL configuration, view layer, admin registration and smoke test. Django's built-in authentication and permission framework provides the account foundation. SQLite is configured for zero-service local setup. PostgreSQL can be selected through a deployment-specific settings override.

## Request flow
1. Browser requests a route.
2. Project URL configuration dispatches to a domain app.
3. View applies authentication and ownership checks where relevant.
4. Django ORM reads or writes domain records.
5. Template renders the response.

## Security boundaries
- CSRF middleware is enabled.
- Passwords are handled by Django authentication.
- User-owned snippets are filtered by the authenticated owner.
- Challenge submissions are stored only; arbitrary code is not executed.
- Production deployment must replace the development secret and configure secure cookies, HTTPS, allowed hosts and a hardened database.
