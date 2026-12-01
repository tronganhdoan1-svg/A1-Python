import mysql.connector
import os
from dotenv import load_dotenv
from flask import Flask, session, request, render_template, url_for, redirect

load_dotenv()

app = Flask(__name__)

app.config['SECRET_KEY'] = os.getenv('SECRET_KEY')


def get_connection():
    return mysql.connector.connect(
        host=os.getenv('MYSQL_HOST'),
        user=os.getenv('MYSQL_USER'),
        password=os.getenv('MYSQL_PASSWORD'),
        database=os.getenv('MYSQL_DB')
    )


# ---------- Public pages ----------

@app.route("/")
def home():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    # LEFT JOIN keeps articles with zero likes, COUNT adds up the likes per article
    cursor.execute('''
        SELECT `Article`.*, COUNT(`ArticleLike`.`userId`) AS `likeCount`
        FROM `Article`
        LEFT JOIN `ArticleLike` ON `ArticleLike`.`articleId` = `Article`.`articleId`
        GROUP BY `Article`.`articleId`
        ORDER BY `Article`.`createdAt` DESC
        ''')
    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    featured = None
    industry = []
    technical = []
    career = []

    for row in rows:
        if row["isFeatured"] == 1:
            featured = row
        elif row["category"] == "Industry":
            industry.append(row)
        elif row["category"] == "Technical":
            technical.append(row)
        elif row["category"] == "Career":
            career.append(row)

    return render_template("index.html", featured=featured,
                           industry=industry, technical=technical, career=career)


@app.route("/article/<article_id>")
def article(article_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute('''
        SELECT * FROM `Article`
        WHERE `articleId` = %s
        ''', (article_id,))
    row = cursor.fetchone()

    if row is None:
        cursor.close()
        conn.close()
        return render_template("message.html", heading="Article not found",
                               message="That article does not exist.",
                               link="/", link_text="Go back"), 404

    # total likes, shown to everyone
    cursor.execute('''
        SELECT COUNT(*) AS `total` FROM `ArticleLike`
        WHERE `articleId` = %s
        ''', (article_id,))
    like_count = cursor.fetchone()["total"]

    # has the logged-in user liked this article?
    liked = False
    if session.get("logged_in"):
        cursor.execute('''
            SELECT * FROM `ArticleLike`
            WHERE `userId` = %s AND `articleId` = %s
            ''', (session["user_id"], article_id))
        if cursor.fetchone():
            liked = True

    cursor.close()
    conn.close()

    return render_template("article.html", article=row, like_count=like_count, liked=liked)


@app.route("/about")
def about():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute('''
        SELECT `content` FROM `Page`
        WHERE `pageName` = 'about'
        ''')
    row = cursor.fetchone()

    cursor.close()
    conn.close()

    return render_template("about.html", about=row["content"])


# ---------- a) Contact form ----------

@app.route("/contact")
def contact():
    return render_template("contact.html")


@app.route("/process-contact", methods=["POST"])
def process_contact():
    name = request.form.get('name', '').strip()
    email = request.form.get('email', '').strip()
    interests = request.form.getlist('interests')
    role = request.form.get('role')

    # check the data on the server too, the browser checks can be skipped
    if name == "" or email == "" or "@" not in email:
        return render_template("contact.html", error="Please enter your name and a valid email.")

    if role not in ["Writer", "Contributor", "Administrator"]:
        return render_template("contact.html", error="Please choose a role.")

    allowed = ["Industry", "Technical", "Career"]
    chosen = []
    for interest in interests:
        if interest in allowed:
            chosen.append(interest)

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO `ContactSubmission` (`name`, `email`, `interests`, `role`)
        VALUES (%s, %s, %s, %s)
        ''', (name, email, ",".join(chosen), role))

    conn.commit()

    cursor.close()
    conn.close()

    return render_template("contact-thanks.html", name=name, email=email)


# ---------- b) Login, logout and the admin dashboard ----------

def is_admin():
    return session.get("logged_in") and session.get("role") == 1


def not_allowed():
    return render_template("message.html", heading="Not allowed",
                           message="You need to log in as an administrator to see this page.",
                           link="/login", link_text="Log in"), 403


@app.route("/login")
def login():
    return render_template("login.html")


@app.route("/process-login", methods=["POST"])
def process_login():
    username = request.form.get('username')
    password = request.form.get('password')

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute('''
        SELECT * FROM `User`
        WHERE `username` = %s AND `password` = %s
        ''', (username, password))
    row = cursor.fetchone()

    cursor.close()
    conn.close()

    if row:
        session["user_id"] = row["userId"]
        session["username"] = row["username"]
        session["role"] = row["role"]
        session["logged_in"] = True

        if row["role"] == 1:
            return redirect(url_for('admin'))
        return redirect(url_for('home'))
    else:
        return render_template("login.html", error="Wrong username or password.")


@app.route("/logout")
def logout():
    session.clear()
    return render_template("message.html", heading="Logged out",
                           message="You have been logged out.",
                           link="/", link_text="Go home")


@app.route("/admin")
def admin():
    if not is_admin():
        return not_allowed()

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute('''
        SELECT * FROM `Article`
        ORDER BY `articleId`
        ''')
    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template("admin.html", rows=rows)


# ---------- b1) Add, edit and delete articles ----------

def read_article_form():
    # collects the article fields from the add and edit forms
    return {
        "title": request.form.get('title', '').strip(),
        "author": request.form.get('author', '').strip(),
        "category": request.form.get('category'),
        "image": request.form.get('image', '').strip(),
        "imageAlt": request.form.get('imageAlt', '').strip(),
        "preview": request.form.get('preview', '').strip(),
        "body": request.form.get('body', '').replace('\r\n', '\n').strip(),
        "sourceUrl": request.form.get('sourceUrl', '').strip()
    }


def article_form_is_valid(data):
    for value in data.values():
        if value == "" or value is None:
            return False
    return data["category"] in ["Industry", "Technical", "Career"]


@app.route("/add-article")
def add_article():
    if not is_admin():
        return not_allowed()
    return render_template("article-form.html", heading="Add Article",
                           action="/process-add-article", row=None)


@app.route("/process-add-article", methods=["POST"])
def process_add_article():
    if not is_admin():
        return not_allowed()

    data = read_article_form()
    if not article_form_is_valid(data):
        return render_template("article-form.html", heading="Add Article",
                               action="/process-add-article", row=data,
                               error="Please fill in every field.")

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO `Article` (`title`, `author`, `category`, `image`, `imageAlt`,
                               `preview`, `body`, `sourceUrl`)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        ''', (data["title"], data["author"], data["category"], data["image"],
              data["imageAlt"], data["preview"], data["body"], data["sourceUrl"]))

    conn.commit()

    cursor.close()
    conn.close()

    return render_template("message.html", heading="Article added",
                           message="The article was added.",
                           link="/admin", link_text="Back to dashboard")


@app.route("/edit-article/<article_id>")
def edit_article(article_id):
    if not is_admin():
        return not_allowed()

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute('''
        SELECT * FROM `Article`
        WHERE `articleId` = %s
        ''', (article_id,))
    row = cursor.fetchone()

    cursor.close()
    conn.close()

    if row is None:
        return render_template("message.html", heading="Article not found",
                               message="That article does not exist.",
                               link="/admin", link_text="Back to dashboard"), 404

    return render_template("article-form.html", heading="Edit Article",
                           action="/confirm-edit-article", row=row)


@app.route("/confirm-edit-article", methods=["POST"])
def confirm_edit_article():
    if not is_admin():
        return not_allowed()

    article_id = request.form.get('articleId')
    data = read_article_form()
    if not article_form_is_valid(data):
        data["articleId"] = article_id
        return render_template("article-form.html", heading="Edit Article",
                               action="/confirm-edit-article", row=data,
                               error="Please fill in every field.")

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        UPDATE `Article` SET `title` = %s, `author` = %s, `category` = %s,
            `image` = %s, `imageAlt` = %s, `preview` = %s, `body` = %s, `sourceUrl` = %s
        WHERE `articleId` = %s
        ''', (data["title"], data["author"], data["category"], data["image"],
              data["imageAlt"], data["preview"], data["body"], data["sourceUrl"], article_id))

    conn.commit()

    cursor.close()
    conn.close()

    return render_template("message.html", heading="Article updated",
                           message="Your changes were saved.",
                           link="/admin", link_text="Back to dashboard")


@app.route("/delete-article/<article_id>")
def delete_article(article_id):
    if not is_admin():
        return not_allowed()

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute('''
        SELECT * FROM `Article`
        WHERE `articleId` = %s
        ''', (article_id,))
    row = cursor.fetchone()

    cursor.close()
    conn.close()

    if row is None:
        return render_template("message.html", heading="Article not found",
                               message="That article does not exist.",
                               link="/admin", link_text="Back to dashboard"), 404

    return render_template("delete-article.html", row=row)


@app.route("/confirm-delete-article", methods=["POST"])
def confirm_delete_article():
    if not is_admin():
        return not_allowed()

    article_id = request.form.get('articleId')

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        DELETE FROM `Article` WHERE `articleId` = %s
        ''', (article_id,))

    conn.commit()

    cursor.close()
    conn.close()

    return render_template("message.html", heading="Article deleted",
                           message="The article was deleted.",
                           link="/admin", link_text="Back to dashboard")


# ---------- b2) Set the featured article ----------

@app.route("/set-featured", methods=["POST"])
def set_featured():
    if not is_admin():
        return not_allowed()

    article_id = request.form.get('articleId')

    conn = get_connection()
    cursor = conn.cursor()

    # only one article can be featured: un-feature all, then feature the chosen one.
    # both updates are saved together by the single commit below.
    cursor.execute('''
        UPDATE `Article` SET `isFeatured` = 0
        ''')
    cursor.execute('''
        UPDATE `Article` SET `isFeatured` = 1
        WHERE `articleId` = %s
        ''', (article_id,))

    conn.commit()

    cursor.close()
    conn.close()

    return redirect(url_for('admin'))


# ---------- b3) Edit the About page ----------

@app.route("/edit-about")
def edit_about():
    if not is_admin():
        return not_allowed()

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute('''
        SELECT `content` FROM `Page`
        WHERE `pageName` = 'about'
        ''')
    row = cursor.fetchone()

    cursor.close()
    conn.close()

    return render_template("edit-about.html", content=row["content"])


@app.route("/confirm-edit-about", methods=["POST"])
def confirm_edit_about():
    if not is_admin():
        return not_allowed()

    content = request.form.get('content', '').replace('\r\n', '\n').strip()
    if content == "":
        return render_template("edit-about.html", content=content,
                               error="The About text cannot be empty.")

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        UPDATE `Page` SET `content` = %s
        WHERE `pageName` = 'about'
        ''', (content,))

    conn.commit()

    cursor.close()
    conn.close()

    return render_template("message.html", heading="About page updated",
                           message="The About page text was saved.",
                           link="/about", link_text="View the About page")


# ---------- b4) View contact form submissions ----------

@app.route("/contact-submissions")
def contact_submissions():
    if not is_admin():
        return not_allowed()

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute('''
        SELECT * FROM `ContactSubmission`
        ORDER BY `submittedAt` DESC, `contactId` DESC
        ''')
    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template("contact-submissions.html", rows=rows)


# ---------- c) Member registration ----------

@app.route("/register")
def register():
    return render_template("register.html")


@app.route("/process-register", methods=["POST"])
def process_register():
    username = request.form.get('username', '').strip()
    email = request.form.get('email', '').strip()
    password = request.form.get('password', '')

    if username == "" or "@" not in email or len(password) < 8:
        return render_template("register.html",
                               error="Please enter a username, a valid email and a password of at least 8 characters.")

    conn = get_connection()
    cursor = conn.cursor()

    try:
        # role is always 2 (member). The form cannot choose the role,
        # otherwise anyone could register as an administrator.
        cursor.execute('''
            INSERT INTO `User` (`username`, `email`, `password`, `role`)
            VALUES (%s, %s, %s, 2)
            ''', (username, email, password))
        conn.commit()
    except mysql.connector.IntegrityError:
        # the UNIQUE keys on username and email reject duplicates
        cursor.close()
        conn.close()
        return render_template("register.html",
                               error="That username or email is already registered.")

    cursor.close()
    conn.close()

    return render_template("login.html", message="Registration complete. You can log in now.")


# ---------- c) Like and unlike articles ----------

@app.route("/like", methods=["POST"])
def like():
    if not session.get("logged_in"):
        return redirect(url_for('login'))

    article_id = request.form.get('articleId')

    conn = get_connection()
    cursor = conn.cursor()
    # INSERT IGNORE: if the user already liked it, the primary key blocks a second row
    cursor.execute('''
        INSERT IGNORE INTO `ArticleLike` (`userId`, `articleId`)
        VALUES (%s, %s)
        ''', (session["user_id"], article_id))

    conn.commit()

    cursor.close()
    conn.close()

    return redirect(url_for('article', article_id=article_id))


@app.route("/unlike", methods=["POST"])
def unlike():
    if not session.get("logged_in"):
        return redirect(url_for('login'))

    article_id = request.form.get('articleId')

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        DELETE FROM `ArticleLike`
        WHERE `userId` = %s AND `articleId` = %s
        ''', (session["user_id"], article_id))

    conn.commit()

    cursor.close()
    conn.close()

    return redirect(url_for('article', article_id=article_id))
