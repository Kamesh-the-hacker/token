from flask import Flask, request, redirect, render_template
import base64

app = Flask(__name__)

# 🔐 secret flag
FLAG = "ZYR{open_redirect_token_abuse_06}"

# ================= HOME =================
@app.route("/")
def home():
    return render_template("login.html")


# ================= LOGIN =================
@app.route("/login")
def login():
    next_url = request.args.get("next", "/dashboard")

    # normal user token
    token = base64.b64encode(b"user").decode()

    # ❌ vulnerable redirect (no validation)
    return redirect(f"{next_url}?token={token}")


# ================= DASHBOARD =================
@app.route("/dashboard")
def dashboard():
    token = request.args.get("token", "")

    try:
        role = base64.b64decode(token).decode()
    except:
        role = "invalid"

    return f"""
    <h2>User Dashboard</h2>
    <p>Role: {role}</p>
    """


# ================= ADMIN =================
@app.route("/admin")
def admin():
    token = request.args.get("token", "")

    try:
        role = base64.b64decode(token).decode()
    except:
        return "Invalid token"

    # ❌ weak logic flaw
    if "admin" in role:
        return f"<h2>Admin Panel</h2><p>{FLAG}</p>"

    return "Access Denied"


if __name__ == "__main__":
    app.run(debug=True)