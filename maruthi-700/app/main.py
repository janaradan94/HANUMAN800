"""HANUMAN 800 - shop with wallet, deposits, withdrawals and an admin page (FastAPI + PostgreSQL)."""
import hashlib
import hmac
import json
import mimetypes
import os
import re
import time
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Literal

from dotenv import load_dotenv

load_dotenv()

mimetypes.add_type("text/javascript", ".js")
mimetypes.add_type("text/css", ".css")

from fastapi import APIRouter, Depends, FastAPI, Header, HTTPException  # noqa: E402
from fastapi.middleware.cors import CORSMiddleware  # noqa: E402
from fastapi.staticfiles import StaticFiles  # noqa: E402
from psycopg.errors import UniqueViolation  # noqa: E402
from psycopg.rows import dict_row  # noqa: E402
from psycopg_pool import ConnectionPool  # noqa: E402
from pydantic import BaseModel, Field  # noqa: E402

from .security import hash_password, make_token, read_token, verify_password  # noqa: E402

DATABASE_URL = os.environ["DATABASE_URL"]
ADMIN_USER = os.environ.get("ADMIN_USER", "admin").strip()
ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "admin123")
MAX_QR_CHARS = 4_000_000          # scanner image, about 3 MB
MAX_MONEY = Decimal("10000000")   # 1 crore per entry

pool = ConnectionPool(DATABASE_URL, min_size=1, max_size=10, kwargs={"row_factory": dict_row}, open=True)

SETTLEMENT_SCHEMA_SQL = """
CREATE TABLE IF NOT EXISTS win_settlement (
  id BIGSERIAL PRIMARY KEY,
  order_id BIGINT NOT NULL,
  user_id BIGINT NOT NULL REFERENCES app_user(id) ON DELETE CASCADE,
  market TEXT NOT NULL,
  game_type TEXT NOT NULL,
  session TEXT NOT NULL DEFAULT 'NONE',
  matched_number TEXT NOT NULL,
  stake NUMERIC(12, 2) NOT NULL,
  multiplier NUMERIC(12, 2) NOT NULL,
  payout NUMERIC(12, 2) NOT NULL,
  settled_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  CONSTRAINT uq_win_settlement_order_session UNIQUE (order_id, session)
);
CREATE INDEX IF NOT EXISTS idx_win_settlement_user
  ON win_settlement(user_id, settled_at DESC);
"""


def init_settlement_schema() -> None:
    with pool.connection() as conn:
        conn.execute(SETTLEMENT_SCHEMA_SQL)


init_settlement_schema()

# Two separate apps share this code and the database:
#   user_app  -> customers (also mounts admin_app at /admin and exposes /api/admin/* for standalone admin host)
#   admin_app -> standalone admin app (can also run as its own Render service)
user_api = APIRouter()
admin_api = APIRouter()

# Changing ADMIN_PASSWORD in .env logs the admin out everywhere.
ADMIN_SUBJECT = "admin-" + hashlib.sha256(f"{ADMIN_USER}:{ADMIN_PASSWORD}".encode()).hexdigest()[:16]

PAYOUT_MULTIPLIERS = {
    "single_digit": Decimal("9"),
    "single_bulk": Decimal("9"),
    "jodi_digit": Decimal("95"),
    "jodi_bulk": Decimal("95"),
    "single_panna": Decimal("150"),
    "single_panna_blk": Decimal("150"),
    "double_panna": Decimal("300"),
    "double_panna_blk": Decimal("300"),
}

GAME_TYPE_KEY_MAP = {
    "single digit": "single_digit",
    "single digit bulk": "single_bulk",
    "jodi digit": "jodi_digit",
    "jodi digit bulk": "jodi_bulk",
    "single panna": "single_panna",
    "single panna bulk": "single_panna_blk",
    "double panna": "double_panna",
    "double panna bulk": "double_panna_blk",
}


# ------------------------------------------------------------------ helpers
def money(value, label="amount") -> Decimal:
    try:
        d = Decimal(str(value)).quantize(Decimal("0.01"))
    except (InvalidOperation, ValueError):
        raise HTTPException(400, f"Enter a valid {label}")
    if d <= 0 or d > MAX_MONEY:
        raise HTTPException(400, f"Enter a valid {label}")
    return d


def bearer(authorization: str = Header(default="")) -> str:
    token = authorization.removeprefix("Bearer ").strip()
    subject = read_token(token) if token else None
    if not subject:
        raise HTTPException(401, "Please log in again")
    return subject


def current_user(subject: str = Depends(bearer)) -> int:
    if not subject.startswith("u"):
        raise HTTPException(401, "Please log in again")
    return int(subject[1:])


def current_admin(subject: str = Depends(bearer)) -> None:
    if subject != ADMIN_SUBJECT:
        raise HTTPException(401, "Please log in again")


def rows(cur) -> list[dict]:
    out = []
    for r in cur.fetchall():
        r = dict(r)
        for k, v in r.items():
            if isinstance(v, Decimal):
                r[k] = float(v)
        if r.get("at") is not None:
            r["at"] = int(r["at"].timestamp() * 1000)
        out.append(r)
    return out


def settings(cur) -> dict:
    cur.execute("SELECT key, value FROM app_setting WHERE key IN ('qr','upi')")
    s = {r["key"]: r["value"] for r in cur.fetchall()}
    return {"qr": s.get("qr", ""), "upi": s.get("upi", "")}


def market_results(cur) -> dict:
    cur.execute("SELECT value FROM app_setting WHERE key = 'results_json'")
    r = cur.fetchone()
    if not r or not r.get("value"):
        return {}
    try:
        data = json.loads(r["value"])
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def _digit_sum_mod10(pana: str) -> str:
    digits = re.sub(r"\D", "", pana or "")
    if len(digits) != 3:
        return ""
    return str(sum(int(ch) for ch in digits) % 10)


def _parse_result_entry(entry: dict, fallback_raw: str) -> dict | None:
    open_pana = re.sub(r"\D", "", str(entry.get("open_pana") or ""))
    jodi = re.sub(r"\D", "", str(entry.get("jodi") or ""))
    close_pana = re.sub(r"\D", "", str(entry.get("close_pana") or ""))

    if len(open_pana) != 3 or len(close_pana) != 3:
        m = re.search(r"(\d{3})\D+(\d{2})\D+(\d{3})", fallback_raw or "")
        if m:
            open_pana, jodi, close_pana = m.group(1), m.group(2), m.group(3)

    open_digit = _digit_sum_mod10(open_pana) if len(open_pana) == 3 else ""
    close_digit = _digit_sum_mod10(close_pana) if len(close_pana) == 3 else ""
    if len(jodi) != 2 and open_digit and close_digit:
        jodi = open_digit + close_digit

    if not open_digit and len(jodi) != 2 and not close_digit:
        return None

    return {
        "open_pana": open_pana if len(open_pana) == 3 else "",
        "jodi": jodi if len(jodi) == 2 else "",
        "close_pana": close_pana if len(close_pana) == 3 else "",
        "open_digit": open_digit,
        "close_digit": close_digit,
    }


def _parse_order_item(item: str):
    m = re.match(r"^([^(:]+?)(?:\s*\((OPEN|CLOSE)\))?\s*:\s*(.+)$", (item or "").strip(), re.I)
    if not m:
        return None
    game_key = GAME_TYPE_KEY_MAP.get(m.group(1).strip().lower())
    if not game_key:
        return None
    session = (m.group(2) or "NONE").upper()
    num = m.group(3).strip()
    return game_key, session, num


def settle_market_wins(conn, market: str, entry: dict) -> int:
    parsed = _parse_result_entry(entry, str(entry.get("result") or ""))
    if not parsed:
        return 0

    orders = conn.execute(
        """
        SELECT id, user_id, item, total
        FROM purchase_order
        WHERE UPPER(category) = UPPER(%s)
        """,
        (market,),
    ).fetchall()

    settled_count = 0
    for order in orders:
        info = _parse_order_item(order["item"])
        if not info:
            continue
        game_key, session, num = info
        multiplier = PAYOUT_MULTIPLIERS.get(game_key)
        if not multiplier:
            continue

        won = False
        if game_key in ("single_digit", "single_bulk"):
            won = (
                (session == "OPEN" and bool(parsed["open_digit"]) and num == parsed["open_digit"])
                or (session == "CLOSE" and bool(parsed["close_digit"]) and num == parsed["close_digit"])
            )
        elif game_key in ("jodi_digit", "jodi_bulk"):
            won = bool(parsed["jodi"]) and num == parsed["jodi"]
        elif game_key in ("single_panna", "single_panna_blk", "double_panna", "double_panna_blk"):
            won = (
                (session == "OPEN" and bool(parsed["open_pana"]) and num == parsed["open_pana"])
                or (session == "CLOSE" and bool(parsed["close_pana"]) and num == parsed["close_pana"])
            )

        if not won:
            continue

        stake = Decimal(str(order["total"]))
        payout = (stake * multiplier).quantize(Decimal("0.01"))

        inserted = conn.execute(
            """
            INSERT INTO win_settlement
                (order_id, user_id, market, game_type, session, matched_number, stake, multiplier, payout)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            ON CONFLICT (order_id, session) DO NOTHING
            RETURNING id
            """,
            (order["id"], order["user_id"], market, game_key, session, num, stake, multiplier, payout),
        ).fetchone()

        if not inserted:
            continue

        conn.execute("SELECT id FROM app_user WHERE id = %s FOR UPDATE", (order["user_id"],))
        conn.execute(
            "UPDATE app_user SET balance = balance + %s, updated_at = now() WHERE id = %s",
            (payout, order["user_id"]),
        )
        conn.execute(
            "INSERT INTO wallet_adjustment (user_id, amount, reason) VALUES (%s, %s, %s)",
            (order["user_id"], payout, f"Win {market} {order['item']}"),
        )
        settled_count += 1

    return settled_count


# Same field names for the user page and the admin page.
SQL_USERS = "SELECT u.id, u.mobile AS mob, u.full_name AS name, u.email AS mail, u.balance AS bal, u.created_at AS at FROM app_user u"
SQL_DEPS = ("SELECT d.id, u.mobile AS mob, d.amount AS amt, d.utr, d.status AS st, d.created_at AS at "
            "FROM deposit d JOIN app_user u ON u.id = d.user_id")
SQL_WDS = ("SELECT w.id, u.mobile AS mob, w.amount AS amt, w.account_name AS name, w.account_number AS acc, "
           "w.bank_name AS bank, w.ifsc, w.status AS st, w.created_at AS at "
           "FROM withdrawal w JOIN app_user u ON u.id = w.user_id")
SQL_ORDERS = ("SELECT o.id, u.mobile AS mob, o.category, o.item, o.price, o.quantity AS qty, o.total, o.created_at AS at "
              "FROM purchase_order o JOIN app_user u ON u.id = o.user_id")
SQL_ADJ = ("SELECT a.id, u.mobile AS mob, a.amount AS amt, a.reason, a.created_at AS at "
           "FROM wallet_adjustment a JOIN app_user u ON u.id = a.user_id")


# ------------------------------------------------------------------ register / login
class RegisterIn(BaseModel):
    full_name: str = Field(min_length=1, max_length=100)
    mobile: str
    email: str = Field(default="", max_length=200)
    password: str = Field(min_length=4, max_length=200)


class LoginIn(BaseModel):
    mobile: str
    password: str


class ChangePasswordIn(BaseModel):
    old_password: str = Field(min_length=1, max_length=200)
    new_password: str = Field(min_length=4, max_length=200)


@user_api.post("/api/register", status_code=201)
def register(body: RegisterIn):
    mobile = body.mobile.strip()
    if not re.fullmatch(r"[0-9]{10}", mobile):
        raise HTTPException(400, "Enter a 10-digit mobile number")
    email = body.email.strip()
    if email and not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        raise HTTPException(400, "Enter a valid email or leave it empty")
    try:
        with pool.connection() as conn:
            r = conn.execute(
                "INSERT INTO app_user (mobile, full_name, email, password_hash) VALUES (%s,%s,%s,%s) RETURNING id",
                (mobile, body.full_name.strip(), email, hash_password(body.password)),
            ).fetchone()
    except UniqueViolation:
        raise HTTPException(409, "This mobile is already registered")
    return {"token": make_token(f"u{r['id']}")}


@user_api.post("/api/login")
def login(body: LoginIn):
    with pool.connection() as conn:
        r = conn.execute("SELECT id, password_hash FROM app_user WHERE mobile = %s", (body.mobile.strip(),)).fetchone()
    if not r or not verify_password(body.password, r["password_hash"]):
        raise HTTPException(401, "Wrong mobile or password")
    return {"token": make_token(f"u{r['id']}")}


@user_api.post("/api/change-password")
def change_password(body: ChangePasswordIn, user_id: int = Depends(current_user)):
    with pool.connection() as conn:
        r = conn.execute("SELECT password_hash FROM app_user WHERE id = %s FOR UPDATE", (user_id,)).fetchone()
        if not r:
            raise HTTPException(401, "Please log in again")
        if not verify_password(body.old_password, r["password_hash"]):
            raise HTTPException(400, "Current password is wrong")
        if body.old_password == body.new_password:
            raise HTTPException(400, "New password must be different from current password")
        conn.execute(
            "UPDATE app_user SET password_hash = %s, updated_at = now() WHERE id = %s",
            (hash_password(body.new_password), user_id),
        )
    return {"ok": True}


class AdminLoginIn(BaseModel):
    username: str
    password: str


@admin_api.post("/api/admin/login")
def admin_login(body: AdminLoginIn):
    ok_user = hmac.compare_digest(body.username.strip().encode(), ADMIN_USER.encode())
    ok_pw = hmac.compare_digest(body.password.encode(), ADMIN_PASSWORD.encode())
    if not (ok_user and ok_pw):
        raise HTTPException(401, "Wrong admin username or password")
    return {"token": make_token(ADMIN_SUBJECT)}


# ------------------------------------------------------------------ user
@user_api.get("/api/results")
def public_results():
    with pool.connection() as conn, conn.cursor() as cur:
        return {"results": market_results(cur)}


@user_api.get("/api/me/state")
def my_state(user_id: int = Depends(current_user)):
    with pool.connection() as conn, conn.cursor() as cur:
        cur.execute(SQL_USERS + " WHERE u.id = %s", (user_id,))
        users = rows(cur)
        if not users:
            raise HTTPException(401, "Please log in again")
        out = {"me": users[0], **settings(cur), "results": market_results(cur)}
        for key, sql in (("deps", SQL_DEPS), ("wds", SQL_WDS), ("orders", SQL_ORDERS), ("adj", SQL_ADJ)):
            cur.execute(sql + " WHERE u.id = %s ORDER BY 1 DESC", (user_id,))
            out[key] = rows(cur)
    return out


class DepositIn(BaseModel):
    amount: float
    utr: str = Field(min_length=4, max_length=40)


@user_api.post("/api/deposits", status_code=201)
def new_deposit(body: DepositIn, user_id: int = Depends(current_user)):
    amt, utr = money(body.amount), body.utr.strip()
    if not utr:
        raise HTTPException(400, "Upload payment screenshot to detect UTR")
    try:
        with pool.connection() as conn:
            conn.execute("INSERT INTO deposit (user_id, amount, utr) VALUES (%s,%s,%s)", (user_id, amt, utr))
    except UniqueViolation:
        raise HTTPException(409, "UTR already given")
    return {"ok": True}


class WithdrawIn(BaseModel):
    amount: float
    account_name: str = Field(min_length=1, max_length=100)
    account_number: str = Field(min_length=6, max_length=20)
    bank_name: str = Field(min_length=2, max_length=100)
    ifsc: str


@user_api.post("/api/withdrawals", status_code=201)
def new_withdrawal(body: WithdrawIn, user_id: int = Depends(current_user)):
    amt = money(body.amount)
    acc = body.account_number.strip()
    ifsc = body.ifsc.strip().upper()
    if not re.fullmatch(r"[0-9]{6,20}", acc):
        raise HTTPException(400, "Enter a valid bank account number (digits only)")
    if not re.fullmatch(r"[A-Z]{4}0[A-Z0-9]{6}", ifsc):
        raise HTTPException(400, "Enter a valid 11-character IFSC code")
    with pool.connection() as conn:
        bal = conn.execute("SELECT balance FROM app_user WHERE id = %s FOR UPDATE", (user_id,)).fetchone()["balance"]
        if bal < amt:
            raise HTTPException(400, "Amount is more than your balance")
        conn.execute("UPDATE app_user SET balance = balance - %s, updated_at = now() WHERE id = %s", (amt, user_id))
        conn.execute(
            "INSERT INTO withdrawal (user_id, amount, account_name, account_number, bank_name, ifsc) VALUES (%s,%s,%s,%s,%s,%s)",
            (user_id, amt, body.account_name.strip(), acc, body.bank_name.strip(), ifsc),
        )
    return {"ok": True}


class OrderIn(BaseModel):
    category: str = Field(min_length=1, max_length=40)
    item: str = Field(min_length=1, max_length=120)
    price: float
    quantity: int = Field(ge=1, le=1_000_000)


@user_api.post("/api/orders", status_code=201)
def new_order(body: OrderIn, user_id: int = Depends(current_user)):
    price = money(body.price, "price")
    total = price * body.quantity
    with pool.connection() as conn:
        bal = conn.execute("SELECT balance FROM app_user WHERE id = %s FOR UPDATE", (user_id,)).fetchone()["balance"]
        if bal < total:
            raise HTTPException(400, "Not enough wallet balance. Please deposit.")
        conn.execute("UPDATE app_user SET balance = balance - %s, updated_at = now() WHERE id = %s", (total, user_id))
        conn.execute(
            "INSERT INTO purchase_order (user_id, category, item, price, quantity, total) VALUES (%s,%s,%s,%s,%s,%s)",
            (user_id, body.category.strip(), body.item.strip(), price, body.quantity, total),
        )
    return {"ok": True}


# ------------------------------------------------------------------ admin
@admin_api.get("/api/admin/state", dependencies=[Depends(current_admin)])
def admin_state():
    with pool.connection() as conn, conn.cursor() as cur:
        out = {**settings(cur), "results": market_results(cur)}
        for key, sql in (("users", SQL_USERS), ("deps", SQL_DEPS), ("wds", SQL_WDS), ("orders", SQL_ORDERS), ("adj", SQL_ADJ)):
            cur.execute(sql + " ORDER BY 1 DESC")
            out[key] = rows(cur)
    return out


class ResultIn(BaseModel):
    market: str = Field(min_length=1, max_length=60)
    open_pana: str = Field(default="***", max_length=10)
    jodi: str = Field(default="**", max_length=10)
    close_pana: str = Field(default="***", max_length=10)
    result: str = Field(default="", max_length=32)


@admin_api.post("/api/admin/results", dependencies=[Depends(current_admin)])
def set_result(body: ResultIn):
    market = body.market.strip().upper()
    open_pana = (body.open_pana or "***").strip()
    jodi = (body.jodi or "**").strip()
    close_pana = (body.close_pana or "***").strip()

    open_valid = re.fullmatch(r"\d{3}", open_pana) is not None
    close_valid = re.fullmatch(r"\d{3}", close_pana) is not None
    open_d = _digit_sum_mod10(open_pana) if open_valid else ""
    close_d = _digit_sum_mod10(close_pana) if close_valid else ""

    if body.result.strip():
        result = body.result.strip()
    elif open_valid and close_valid:
        computed_jodi = jodi if re.fullmatch(r"\d{2}", jodi) else f"{open_d}{close_d}"
        jodi = computed_jodi
        result = f"{open_pana}-{computed_jodi}-{close_pana}"
    elif open_valid:
        result = f"{open_pana}-{open_d}"
    elif close_valid:
        result = f"{close_d}-{close_pana}"
    else:
        result = f"{open_pana}-{jodi}-{close_pana}"

    with pool.connection() as conn, conn.cursor() as cur:
        data = market_results(cur)
        entry = {
            "market": market,
            "open_pana": open_pana,
            "jodi": jodi,
            "close_pana": close_pana,
            "result": result,
            "updated_at": int(time.time() * 1000),
        }
        data[market] = entry
        conn.execute(
            "INSERT INTO app_setting (key, value) VALUES ('results_json', %s) "
            "ON CONFLICT (key) DO UPDATE SET value = EXCLUDED.value",
            (json.dumps(data),),
        )
        settled_wins = settle_market_wins(conn, market, entry)
    return {"ok": True, "results": data, "settled_wins": settled_wins}


class ReviewIn(BaseModel):
    action: Literal["approve", "reject"]


@admin_api.post("/api/admin/deposits/{deposit_id}/review", dependencies=[Depends(current_admin)])
def review_deposit(deposit_id: int, body: ReviewIn):
    with pool.connection() as conn:
        d = conn.execute("SELECT user_id, amount, status FROM deposit WHERE id = %s FOR UPDATE", (deposit_id,)).fetchone()
        if not d:
            raise HTTPException(404, "Deposit not found")
        if d["status"] != "pending":
            raise HTTPException(409, "This deposit is already handled")
        status = "done" if body.action == "approve" else "rejected"
        conn.execute("UPDATE deposit SET status = %s, reviewed_at = now() WHERE id = %s", (status, deposit_id))
        if status == "done":
            conn.execute("UPDATE app_user SET balance = balance + %s, updated_at = now() WHERE id = %s", (d["amount"], d["user_id"]))
    return {"ok": True}


@admin_api.post("/api/admin/withdrawals/{withdrawal_id}/review", dependencies=[Depends(current_admin)])
def review_withdrawal(withdrawal_id: int, body: ReviewIn):
    """approve = admin has paid it. reject = money goes back to the user's wallet."""
    with pool.connection() as conn:
        w = conn.execute("SELECT user_id, amount, status FROM withdrawal WHERE id = %s FOR UPDATE", (withdrawal_id,)).fetchone()
        if not w:
            raise HTTPException(404, "Withdrawal not found")
        if w["status"] != "pending":
            raise HTTPException(409, "This withdrawal is already handled")
        status = "done" if body.action == "approve" else "rejected"
        conn.execute("UPDATE withdrawal SET status = %s, reviewed_at = now() WHERE id = %s", (status, withdrawal_id))
        if status == "rejected":
            conn.execute("UPDATE app_user SET balance = balance + %s, updated_at = now() WHERE id = %s", (w["amount"], w["user_id"]))
    return {"ok": True}


class AdjustIn(BaseModel):
    type: Literal["add", "cut"]
    amount: float
    reason: str = Field(min_length=2, max_length=200)


@admin_api.post("/api/admin/users/{user_id}/adjust", dependencies=[Depends(current_admin)])
def adjust_wallet(user_id: int, body: AdjustIn):
    amt = money(body.amount)
    with pool.connection() as conn:
        u = conn.execute("SELECT balance FROM app_user WHERE id = %s FOR UPDATE", (user_id,)).fetchone()
        if not u:
            raise HTTPException(404, "User not found")
        if body.type == "cut" and u["balance"] < amt:
            raise HTTPException(400, f"Can't cut more than the user's balance (₹{u['balance']})")
        signed = amt if body.type == "add" else -amt
        conn.execute("UPDATE app_user SET balance = balance + %s, updated_at = now() WHERE id = %s", (signed, user_id))
        conn.execute("INSERT INTO wallet_adjustment (user_id, amount, reason) VALUES (%s,%s,%s)", (user_id, signed, body.reason.strip()))
    return {"ok": True}


class ScannerIn(BaseModel):
    qr: str = ""      # data:image/...;base64,... - empty keeps the current image
    upi: str = Field(default="", max_length=100)


@admin_api.post("/api/admin/scanner", dependencies=[Depends(current_admin)])
def set_scanner(body: ScannerIn):
    with pool.connection() as conn:
        if body.qr:
            if len(body.qr) > MAX_QR_CHARS or not re.fullmatch(r"data:image/(png|jpeg|gif|webp);base64,[A-Za-z0-9+/=]+", body.qr):
                raise HTTPException(400, "Upload a PNG, JPG, GIF or WEBP image under 3 MB")
            conn.execute("INSERT INTO app_setting (key, value) VALUES ('qr', %s) ON CONFLICT (key) DO UPDATE SET value = EXCLUDED.value", (body.qr,))
        conn.execute("INSERT INTO app_setting (key, value) VALUES ('upi', %s) ON CONFLICT (key) DO UPDATE SET value = EXCLUDED.value", (body.upi.strip(),))
    return {"ok": True}


# ------------------------------------------------------------------ the two apps
def health():
    with pool.connection() as conn:
        conn.execute("SELECT 1")
    return {"ok": True}


user_api.add_api_route("/api/health", health)
admin_api.add_api_route("/api/health", health)
STATIC = Path(__file__).parent / "static"

cors_raw = os.environ.get("CORS_ORIGINS", "").strip()
default_origins = [
    "https://hanuman800-admin.onrender.com",
    "https://hanuman800-1.onrender.com",
]
cors_origins = [o.strip().rstrip("/") for o in cors_raw.split(",") if o.strip()] if cors_raw else default_origins
allow_all = "*" in cors_origins

user_app = FastAPI(title="HANUMAN 800 - User API", version="1.0.0")
user_app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"] if allow_all else cors_origins,
    allow_credentials=not allow_all,
    allow_methods=["*"],
    allow_headers=["*"],
)
user_app.include_router(user_api)
user_app.include_router(admin_api)
user_app.mount("/admin", admin_app := FastAPI(title="HANUMAN 800 - Admin API", version="1.0.0"))
admin_app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"] if allow_all else cors_origins,
    allow_credentials=not allow_all,
    allow_methods=["*"],
    allow_headers=["*"],
)
admin_app.include_router(admin_api)
admin_app.mount("/", StaticFiles(directory=STATIC / "admin", html=True), name="admin")
user_app.mount("/", StaticFiles(directory=STATIC / "user", html=True), name="user")
