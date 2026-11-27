# Ela Organics — local academic project

Angular 21 + Django 5.2 + SQLite. No paid API, subscription, images, fonts or external CDN is required at runtime. Product art is original CSS. Prices and products are demonstration data; organic certification is not asserted.

## Requirements
Install Python 3.11–3.13 and Node.js 22.12+ (22 LTS recommended) with npm. Internet is required for the initial dependency download only. All commands below run from the extracted `ela-organics` folder. Do not double-click index.html.

## Windows — terminal 1 (PowerShell)
```
cd backend
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate --run-syncdb
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8000
```
Keep this terminal running. No activation or PowerShell execution-policy change is needed.

## Windows — terminal 2
Open another terminal in the extracted project folder:
```
cd frontend
npm install
npm start
```
Open **http://localhost:4200** in Chrome or Edge. Always use this frontend address; the Angular proxy handles the backend and session cookies. Products are automatically available; no seed command is necessary.

## macOS / Linux
Terminal 1:
```
cd backend
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python manage.py migrate --run-syncdb
.venv/bin/python manage.py check
.venv/bin/python manage.py runserver 127.0.0.1:8000
```
Terminal 2:
```
cd frontend
npm install
npm start
```
Open http://localhost:4200. Stop both servers with Ctrl+C.

## Demonstration workflow
1. Browse all six products; filter Hair, Skin and Lips; search rosemary; sort by price.
2. Click a product to see its detail page and reviews.
3. Create an account using a unique username and password of at least eight characters.
4. Add products to your bag, change quantities and enter a delivery address.
5. Place a demo order. No card information is collected. The backend recalculates totals from its own product prices.
6. View the pending order in My orders; sign out and sign in again to confirm persistence.
7. Open a purchased product and submit a rating and comment.
8. Ask Ela about rosemary, aloe or hair. Ask about an allergy to demonstrate the medical-safety fallback.

## Screenshots for your report
Capture actual screenshots after running the app. This archive does not claim to include verified running-browser screenshots.
Use browser zoom 100%, a 1440 × 900 desktop window if available, and Windows Snipping Tool (Win+Shift+S) / macOS Shift+Cmd+4. Use invented demonstration account and address data only.
Save these in screenshots/:
01-home.png — hero and navigation
02-catalog.png — full collection
03-filter.png — Hair selected with filtered results
04-product.png — product detail
05-account.png — sign-in/create-account form, with password hidden
06-cart.png — products, quantities and total, with fictional delivery data
07-order.png — placed order with pending status
08-review.png — review on a purchased product
09-chatbot.png — rosemary question and answer
10-mobile.png — browser responsive viewport at 390 × 844
Suggested caption: “Figure N. [feature], captured from the local Ela Organics implementation.” Do not present design previews as test evidence.

## Architecture and API
Browser → Angular dev server/proxy → Django JSON API → SQLite.
GET /api/session/ initializes a CSRF cookie and returns session identity.
GET /api/products/?search=rosemary&category=Hair&ordering=price
POST /api/register/, /api/login/: username, password
POST /api/logout/
GET/POST /api/orders/: authenticated and scoped to the current user
POST /api/orders/: items [{id,quantity}], address
GET /api/reviews/?product=1
POST /api/reviews/: product, rating (1–5), comment; requires prior demo order
POST /api/chat/: message
State-changing requests require Django CSRF protection. Passwords are hashed by Django. SQLite persists accounts, orders and reviews. The browser bag persists locally on that browser and is shared between account sessions; it is not an account-specific server cart.

## Verification and limitations
Dependency installation and the Angular production build passed in the authoring environment. Django migrations and system checks passed. Backend smoke checks passed for catalog retrieval, registration, server-calculated order totals and user order history. Python syntax and JSON configuration checks passed. Live browser integration and visual QA have NOT been verified, and no real browser screenshots are supplied. Run the commands below locally before submission:
```
# backend, with virtual-environment Python
python manage.py check
# frontend
npm run build
```
Then execute the demonstration workflow above, recording actual results and screenshots. This is source for a local academic prototype, not a verified production release.

The catalog is a server-side in-code demonstration dataset rather than Product/Category ORM models. Cart persistence is browser-local. There is no real Stripe/PayPal integration, refund flow, inventory management, account recovery, email verification, admin UI or NLP model. Orders remain pending; there is no staff status-update interface. The bot is keyword based and cannot provide personalized medical advice. These limits must be reflected honestly in the report.

## PostgreSQL upgrade
SQLite is intentional for free, simple local use. To migrate, install PostgreSQL locally and `psycopg[binary]` in the virtual environment, create a database, replace DATABASES in core/settings.py with the PostgreSQL engine and environment-provided credentials, and run migrate --run-syncdb. Moving existing SQLite records requires a separate export/import; changing settings does not transfer data.

## Security before any deployment
Replace the development secret, set DEBUG=False, configure allowed hosts and HTTPS secure cookies, use environment secrets, add rate limiting and password validation/recovery, and review all permissions. The same-origin proxy avoids an open CORS configuration. Django's development server is only for local development.

## Troubleshooting
- `ng` missing: run npm install in frontend; npm start uses the project-local CLI.
- npm reports unsupported engine: install Node 22.12+ and reopen the terminal.
- API connection refused: keep Django running on 127.0.0.1:8000.
- CSRF error: refresh localhost:4200 and sign in again; do not mix localhost and 127.0.0.1 frontend URLs.
- Missing database table: run migrate --run-syncdb before starting Django.
- Port busy: stop the previous server. If changing backend port, update frontend/proxy.json and restart Angular.
- Offline dependency install fails: initial Python/npm downloads require working access to PyPI and npm. Runtime uses local resources.

## Free official resources
https://angular.dev/tools/cli/setup-local
https://docs.djangoproject.com/en/5.2/intro/tutorial01/
https://www.django-rest-framework.org/
https://www.postgresql.org/docs/

No third-party image assets or paid services are included. Review the respective dependency licenses before redistribution. Application source is provided for the academic project.
