# IMM News Network: Flask + MySQL (XAMPP)

## Setup
1. Start **Apache** and **MySQL** in the XAMPP Control Panel.
2. Open phpMyAdmin (http://localhost/phpmyadmin) → **Import** → choose `immnewsnetwork.sql` → **Go**.
   This creates the `immnewsnetwork` database with every table and its data.
3. In this folder, create a virtual environment and install the packages:
   ```
   python -m venv .venv
   .venv\Scripts\activate        (Windows)   |   source .venv/bin/activate   (Mac)
   pip install -r requirements.txt
   ```
4. Check `.env` matches your XAMPP login (default XAMPP: user `root`, empty password).
5. Run `flask run` (or `python -m flask run`) and open http://127.0.0.1:5000

## Logins
| Role | Username | Password |
|---|---|---|
| Administrator (added manually in the database) | `admin` | `admin123` |
| Sample member | `member1` | `member123` |


## Database tables
- `User`: administrators (`role` 1) and members (`role` 2)
- `Article`: articles; `isFeatured` = 1 marks the one featured article
- `ArticleLike`: the relationship between a user and an article. The primary key `(userId, articleId)` stops double likes, and likes are deleted with their user or article (`ON DELETE CASCADE`)
- `ContactSubmission`: contact form messages (separate from `User`: the contact form is not a registration form)
- `Page`: editable page text (the About page)

## Features → routes
| Requirement | Routes |
|---|---|
| a) Contact form saved to DB + thank you | `/contact`, `/process-contact` |
| b) Member login | `/login`, `/process-login`, `/logout` |
| b1) Add / edit / delete articles | `/add-article`, `/process-add-article`, `/edit-article/<id>`, `/confirm-edit-article`, `/delete-article/<id>`, `/confirm-delete-article` |
| b2) Set featured article | `/set-featured` (button on `/admin`) |
| b3) Edit About text | `/edit-about`, `/confirm-edit-about` |
| b4) View contact submissions | `/contact-submissions` |
| c) Register as a member | `/register`, `/process-register` |
| c) Like / unlike (saves, then redirects back) | `/like`, `/unlike` |
| c) Total likes for everyone | shown on `/article/<id>` and on homepage cards |

Every admin route checks `session["role"] == 1` first, so typing an admin URL without logging in as an admin is blocked.
