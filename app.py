
from flask import Flask, render_template, request, redirect, url_for, session, flash
import psycopg2

app = Flask(__name__)
app.secret_key = "krishipath_secret_key"


# DATABASE CONNECTION
def get_db_connection():
    return psycopg2.connect(
        host="localhost",
        port="5432",
        database="crop_profit",
        user="postgres",
        password="1234"
    )


# LANGUAGE SELECTION PAGE

# WEBSITE TRANSLATIONS

TRANSLATIONS = {
    "en": {
        "title": "KrishiPath | Smart Crop & Profit Management",
        "home": "Home",
        "login": "Login",
        "register": "Register",
        "tagline": "SMART FARMING • BETTER FUTURE",
        "hero_title": "Grow More. Earn More.",
        "hero_desc": "Manage your crops, calculate income and expenses, and understand your farm profit with KrishiPath.",
        "get_started": "Get Started →",
        "already_registered": "Already Registered? Login",
        "welcome": "Welcome to KrishiPath",
        "welcome_desc": "A simple platform to manage your agricultural records and make better farming decisions.",
        "crop_management": "Crop Management",
        "crop_desc": "Add, save and manage all your crop records in one place.",
        "profit_loss": "Profit & Loss",
        "profit_desc": "Calculate crop income, expenses and total profit easily.",
        "statistics": "Statistical Analysis",
        "statistics_desc": "Understand your crop performance through graphs and reports.",
        "explore": "Explore Agriculture",
        "explore_desc": "Every crop has value. Track it with KrishiPath.",
        "wheat": "Wheat Farming",
        "rice": "Rice Farming",
        "modern": "Modern Agriculture",
        "banner_title": "Make Every Harvest Count!",
        "banner_desc": "Start managing your crop income and expenses today.",
        "join": "Join KrishiPath",
        "footer": "© 2026 KrishiPath | Smart Crop & Profit Management"
    },

    "mr": {
        "title": "कृषिपथ | स्मार्ट पीक आणि नफा व्यवस्थापन",
        "home": "मुख्यपृष्ठ",
        "login": "लॉगिन",
        "register": "नोंदणी",
        "tagline": "स्मार्ट शेती • उज्ज्वल भविष्य",
        "hero_title": "अधिक पिकवा. अधिक कमवा.",
        "hero_desc": "कृषिपथच्या मदतीने तुमच्या पिकांचे व्यवस्थापन करा, उत्पन्न आणि खर्च मोजा आणि शेतीतील नफा समजून घ्या.",
        "get_started": "सुरुवात करा →",
        "already_registered": "आधीच नोंदणी केली आहे? लॉगिन करा",
        "welcome": "कृषिपथमध्ये आपले स्वागत आहे",
        "welcome_desc": "शेतीच्या नोंदी व्यवस्थापित करण्यासाठी आणि चांगले शेतीविषयक निर्णय घेण्यासाठी एक सोपे व्यासपीठ.",
        "crop_management": "पीक व्यवस्थापन",
        "crop_desc": "तुमच्या सर्व पिकांच्या नोंदी एकाच ठिकाणी जोडा, जतन करा आणि व्यवस्थापित करा.",
        "profit_loss": "नफा आणि तोटा",
        "profit_desc": "पिकांचे उत्पन्न, खर्च आणि एकूण नफा सहज मोजा.",
        "statistics": "आकडेवारी विश्लेषण",
        "statistics_desc": "आलेख आणि अहवालांच्या मदतीने पिकांची कामगिरी समजून घ्या.",
        "explore": "शेतीची माहिती",
        "explore_desc": "प्रत्येक पिकाला महत्त्व आहे. कृषिपथच्या मदतीने त्याचा हिशोब ठेवा.",
        "wheat": "गहू शेती",
        "rice": "भात शेती",
        "modern": "आधुनिक शेती",
        "banner_title": "प्रत्येक हंगाम फायदेशीर बनवा!",
        "banner_desc": "आजच तुमच्या पिकांचे उत्पन्न आणि खर्च व्यवस्थापित करा.",
        "join": "कृषिपथमध्ये सहभागी व्हा",
        "footer": "© 2026 कृषिपथ | स्मार्ट पीक आणि नफा व्यवस्थापन"
    },

    "hi": {
        "title": "कृषिपथ | स्मार्ट फसल और लाभ प्रबंधन",
        "home": "होम",
        "login": "लॉगिन",
        "register": "रजिस्टर",
        "tagline": "स्मार्ट खेती • बेहतर भविष्य",
        "hero_title": "अधिक उगाएं। अधिक कमाएं।",
        "hero_desc": "कृषिपथ की मदद से अपनी फसलों का प्रबंधन करें, आय और खर्च की गणना करें और खेती का मुनाफा समझें।",
        "get_started": "शुरू करें →",
        "already_registered": "पहले से रजिस्टर हैं? लॉगिन करें",
        "welcome": "कृषिपथ में आपका स्वागत है",
        "welcome_desc": "खेती के रिकॉर्ड को व्यवस्थित करने और बेहतर कृषि निर्णय लेने के लिए एक सरल प्लेटफॉर्म।",
        "crop_management": "फसल प्रबंधन",
        "crop_desc": "अपनी सभी फसलों के रिकॉर्ड एक ही जगह जोड़ें, सहेजें और व्यवस्थित करें।",
        "profit_loss": "लाभ और हानि",
        "profit_desc": "फसल की आय, खर्च और कुल मुनाफे की आसानी से गणना करें।",
        "statistics": "सांख्यिकीय विश्लेषण",
        "statistics_desc": "चार्ट और रिपोर्ट के माध्यम से अपनी फसलों का प्रदर्शन समझें।",
        "explore": "कृषि की जानकारी",
        "explore_desc": "हर फसल का अपना महत्व है। कृषिपथ के साथ उसका हिसाब रखें।",
        "wheat": "गेहूं की खेती",
        "rice": "चावल की खेती",
        "modern": "आधुनिक कृषि",
        "banner_title": "हर फसल को लाभदायक बनाएं!",
        "banner_desc": "आज ही अपनी फसल की आय और खर्च का प्रबंधन शुरू करें।",
        "join": "कृषिपथ से जुड़ें",
        "footer": "© 2026 कृषिपथ | स्मार्ट फसल और लाभ प्रबंधन"
    }
}


# SHARE TRANSLATIONS WITH ALL HTML PAGES

@app.context_processor
def inject_translations():

    selected_language = session.get("language", "en")

    return {
        "t": TRANSLATIONS.get(
            selected_language,
            TRANSLATIONS["en"]
        ),
        "selected_language": selected_language
    }

# LANGUAGE SELECTION PAGE
@app.route("/language")
def language():
    return render_template("lang.html")


# SET SELECTED LANGUAGE
@app.route("/set-language", methods=["POST"])
def set_language():

    lang = request.form.get("language")

    if lang not in ["mr", "hi", "en"]:
        return redirect(url_for("language"))

    session["language"] = lang

    return redirect(url_for("home"))

# HOME
@app.route("/")
def home():

    if "language" not in session:
        return redirect(url_for("language"))

    return render_template("index.html")


# REGISTER
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":
        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]

        conn = get_db_connection()
        cur = conn.cursor()

        cur.execute("SELECT * FROM users WHERE email=%s", (email,))
        user = cur.fetchone()

        if user:
            flash("Email already registered.")
        else:
            cur.execute(
                "INSERT INTO users (username, email, password) VALUES (%s, %s, %s)",
                (username, email, password)
            )

            conn.commit()
            flash("Registration successful. Please login.")

            cur.close()
            conn.close()

            return redirect(url_for("login"))

        cur.close()
        conn.close()

    return render_template("register.html")


# LOGIN
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        conn = get_db_connection()
        cur = conn.cursor()

        cur.execute(
            "SELECT id, username FROM users WHERE email=%s AND password=%s",
            (email, password)
        )

        user = cur.fetchone()

        cur.close()
        conn.close()

        if user:
            session["user_id"] = user[0]
            session["username"] = user[1]

            return redirect(url_for("dashboard"))

        else:
            flash("Invalid email or password.")

    return render_template("login.html")


# ADD NEW CROP
@app.route("/calculate", methods=["GET", "POST"])
def calculate():

    if "user_id" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":

        try:
            crop_name = request.form["crop_name"].strip()
            quantity = float(request.form["quantity"])
            selling_price = float(request.form["selling_price"])

            seed_cost = float(request.form.get("seed_cost", 0) or 0)
            fertilizer_cost = float(request.form.get("fertilizer_cost", 0) or 0)
            labour_cost = float(request.form.get("labour_cost", 0) or 0)
            water_cost = float(request.form.get("water_cost", 0) or 0)
            other_cost = float(request.form.get("other_cost", 0) or 0)

            total_income = quantity * selling_price

            total_cost = (
                seed_cost + fertilizer_cost + labour_cost
                + water_cost + other_cost
            )

            profit = total_income - total_cost

            conn = get_db_connection()
            cur = conn.cursor()

            cur.execute("""
                INSERT INTO crop_records (
                    user_id, crop_name, quantity, selling_price,
                    total_income, seed_cost, fertilizer_cost,
                    labour_cost, water_cost, other_cost,
                    total_cost, profit
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """, (
                session["user_id"], crop_name, quantity, selling_price,
                total_income, seed_cost, fertilizer_cost,
                labour_cost, water_cost, other_cost,
                total_cost, profit
            ))

            conn.commit()
            cur.close()
            conn.close()

            flash("Crop added successfully! 🌾")

        except (ValueError, KeyError):
            flash("Please enter valid crop details.")

        return redirect(url_for("dashboard"))

    return redirect(url_for("dashboard"))


# DASHBOARD
@app.route("/dashboard")
def dashboard():

    if "user_id" not in session:
        return redirect(url_for("login"))

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT id, crop_name, total_income, total_cost, profit, created_at
        FROM crop_records
        WHERE user_id=%s
        ORDER BY id DESC
    """, (session["user_id"],))

    rows = cur.fetchall()
    crops = []

    for row in rows:
        crops.append({
            "id": row[0],
            "crop_name": row[1],
            "total_income": float(row[2] or 0),
            "total_cost": float(row[3] or 0),
            "profit": float(row[4] or 0),
            "created_at": row[5]
        })

    total_records = len(crops)
    total_income = sum(c["total_income"] for c in crops)
    total_expenses = sum(c["total_cost"] for c in crops)
    net_profit = total_income - total_expenses

    profits = [c["profit"] for c in crops]

    average_profit = sum(profits) / total_records if total_records else 0
    max_profit = max(profits) if profits else 0
    min_profit = min(profits) if profits else 0

    profit_percentage = (
        net_profit / total_expenses * 100 if total_expenses else 0
    )

    # CURRENT YEAR AND PREVIOUS YEAR PROFIT
    current_year = __import__("datetime").date.today().year
    previous_year = current_year - 1

    current_year_profit = 0
    previous_year_profit = 0

    for crop in crops:
        if crop["created_at"]:
            if crop["created_at"].year == current_year:
                current_year_profit += crop["profit"]

            elif crop["created_at"].year == previous_year:
                previous_year_profit += crop["profit"]

    cur.close()
    conn.close()

    return render_template(
        "dashboard.html",
        username=session["username"],
        crops=crops,
        total_records=total_records,
        total_income=round(total_income, 2),
        total_expenses=round(total_expenses, 2),
        net_profit=round(net_profit, 2),
        average_profit=round(average_profit, 2),
        max_profit=round(max_profit, 2),
        min_profit=round(min_profit, 2),
        profit_percentage=round(profit_percentage, 2),
        chart_labels=[c["crop_name"] for c in crops],
        chart_values=[c["profit"] for c in crops],
        current_year=current_year,
        previous_year=previous_year,
        current_year_profit=round(current_year_profit, 2),
        previous_year_profit=round(previous_year_profit, 2)
    )


# LOGOUT
@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)
