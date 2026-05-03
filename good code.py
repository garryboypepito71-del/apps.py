import streamlit as st
import smtplib
import pandas as pd
import uuid
import time
from datetime import datetime
from email.message import EmailMessage

# ═════════════════ CONFIGURATION ═════════════════
SENDER_EMAIL = "garryboypepito71@gmail.com"
SENDER_PASSWORD = "fhyv cimp gync wjmj"
RECEIVER_EMAILS = [
    "garryboypepito2004@gmail.com", 
    "ailyn_peps0678@yahoo.com"
] 
# ═════════════════════════════════════════════════

st.set_page_config(page_title="AILYN CONSTRUCTION PRO", layout="centered")

# --- CSS STYLING ---
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;700;900&display=swap');
    
    @keyframes fadeIn { from { opacity: 0; } to { opacity: 1; } }
    .intro-container { animation: fadeIn 1s ease-out; }

    html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
    
    .pro-header {
        background-color: #1b5e20;
        color: white;
        padding: 30px;
        border-radius: 15px;
        text-align: center;
        margin-bottom: 25px;
    }
    .logo-text { font-size: 32px; font-weight: 900; text-transform: uppercase; margin: 0; }
    
    .stat-card {
        background: #ffffff;
        color: #1b5e20;
        padding: 15px;
        border-radius: 10px;
        margin-top: 15px;
        display: flex;
        justify-content: space-around;
        font-weight: 800;
        font-size: 16px;
    }

    .stButton>button {
        width: 100% !important; border-radius: 8px; border: 2px solid #1b5e20 !important; 
        height: 3.5em; background-color: #ffffff !important; color: #1b5e20 !important; 
        font-weight: 800; transition: 0.3s;
    }
    .stButton>button:hover { background-color: #1b5e20 !important; color: white !important; }
    </style>
    """, unsafe_allow_html=True)

# --- SESSION STATE ---
if 'records' not in st.session_state: st.session_state.records = []
if 'budget_money' not in st.session_state: st.session_state.budget_money = 0.0
if 'leftover_money' not in st.session_state: st.session_state.leftover_money = 0.0
if 'mode' not in st.session_state: st.session_state.mode = "entry"
if 'intro_done' not in st.session_state: st.session_state.intro_done = False

# --- INTRO ---
if not st.session_state.intro_done:
    p = st.empty()
    p.markdown("<div class='intro-container' style='text-align:center;margin-top:100px;'><h1>AILYN SYSTEM LOADED</h1></div>", unsafe_allow_html=True)
    time.sleep(1)
    p.empty()
    st.session_state.intro_done = True

now = datetime.now()
total_funds = st.session_state.budget_money + st.session_state.leftover_money
mat_total = sum(r['Total'] for r in st.session_state.records)
final_balance = total_funds - mat_total

# --- RESPONSIVE EMAIL ENGINE ---
def send_email_report():
    unique_id = str(uuid.uuid4())[:8]
    msg = EmailMessage()
    msg["Subject"] = f"BILLING STATEMENT: {now.strftime('%b %d, %Y')} [{unique_id}]"
    msg["From"] = f"AILYN PRO <{SENDER_EMAIL}>"
    msg["To"] = ", ".join(RECEIVER_EMAILS)

    exp_rows = ""
    for r in st.session_state.records:
        exp_rows += f"""
        <tr>
            <td style="padding: 12px 5px; border-bottom: 1px solid #eeeeee; font-size: 14px;">{r['Qty']}</td>
            <td style="padding: 12px 5px; border-bottom: 1px solid #eeeeee; font-size: 14px; font-weight: bold;">{r['Description']}</td>
            <td align="right" style="padding: 12px 5px; border-bottom: 1px solid #eeeeee; font-size: 14px;">{r['Unit Price']:,.2f}</td>
            <td align="right" style="padding: 12px 5px; border-bottom: 1px solid #eeeeee; font-size: 14px; font-weight: bold;">{r['Total']:,.2f}</td>
        </tr>
        """

    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <style>
            @media only screen and (max-width: 600px) {{
                .container {{ width: 100% !important; padding: 10px !important; }}
                .totals-box {{ width: 100% !important; }}
            }}
        </style>
    </head>
    <body style="margin: 0; padding: 0; background-color: #f8f9fa; font-family: 'Helvetica', Arial, sans-serif;">
        <div class="container" style="max-width: 600px; margin: auto; background: white; padding: 20px; border: 1px solid #e1e1e1;">
            
            <!-- HEADER -->
            <div style="background-color: #1b5e20; color: white; padding: 20px; text-align: center; border-radius: 4px;">
                <h1 style="margin: 0; font-size: 20px; letter-spacing: 2px;">AILYN CONSTRUCTION</h1>
                <p style="margin: 5px 0 0 0; font-size: 10px; text-transform: uppercase;">Materials Inventory Statement</p>
            </div>

            <div style="padding: 20px 0;">
                <p style="font-size: 14px; color: #333;"><b>Statement Date:</b> {now.strftime('%b %d, %Y')}<br>
                <b>Account Status:</b> Active</p>
            </div>

            <!-- TABLE -->
            <table width="100%" style="border-collapse: collapse; margin-bottom: 20px;">
                <thead>
                    <tr style="background-color: #f1f1f1; color: #1b5e20; font-size: 11px;">
                        <th align="left" style="padding: 10px 5px;">QTY</th>
                        <th align="left" style="padding: 10px 5px;">DESCRIPTION</th>
                        <th align="right" style="padding: 10px 5px;">PRICE</th>
                        <th align="right" style="padding: 10px 5px;">TOTAL</th>
                    </tr>
                </thead>
                <tbody>{exp_rows}</tbody>
            </table>

            <!-- TOTALS (GLOBE STYLE) -->
            <div align="right">
                <table class="totals-box" width="280" style="background-color: #f9f9f9; padding: 15px; border-radius: 4px;">
                    <tr>
                        <td style="font-size: 12px; color: #666;">Subtotal:</td>
                        <td align="right" style="font-size: 12px;">PHP {mat_total:,.2f}</td>
                    </tr>
                    <tr>
                        <td style="font-size: 12px; color: #666;">Funds:</td>
                        <td align="right" style="font-size: 12px;">PHP {total_funds:,.2f}</td>
                    </tr>
                    <tr>
                        <td colspan="2" style="border-top: 1px solid #ddd; padding-top: 10px; margin-top: 10px;">
                            <span style="font-size: 16px; font-weight: bold; color: #1b5e20;">AMOUNT DUE</span>
                            <span style="font-size: 16px; font-weight: bold; color: #d32f2f; float: right;">PHP {final_balance:,.2f}</span>
                        </td>
                    </tr>
                </table>
            </div>

            <div style="text-align: center; margin-top: 40px; border-top: 1px solid #eee; padding-top: 20px;">
                <p style="color: #1b5e20; font-weight: bold; font-size: 14px;">THANK YOU FOR YOUR TIME TO SEE THIS EMAIL TAYLIN ❤️</p>
                <p style="font-size: 10px; color: #aaa;">Transaction ID: {unique_id}</p>
            </div>
        </div>
    </body>
    </html>
    """
    msg.add_alternative(html, subtype='html')
    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
            smtp.login(SENDER_EMAIL, SENDER_PASSWORD)
            smtp.send_message(msg)
        st.success("✅ SENT: BILLING STATEMENT DELIVERED")
    except Exception as e: st.error(f"❌ ERROR: {e}")

# --- UI HEADER ---
st.markdown(f"""
    <div class="pro-header">
        <div class="logo-text">AILYN CONSTRUCTION</div>
        <div class="stat-card">
            <div>FUNDS: PHP {total_funds:,.2f}</div>
            <div style="border-left: 2px solid #1b5e20; padding-left: 20px;">BALANCE: PHP {final_balance:,.2f}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

# --- BUTTONS ---
c1, c2, c3 = st.columns(3)
with c1:
    if st.button("📊 SET FUNDS"): st.session_state.mode = "funds"
with c2:
    if st.button("➕ NEW MATERIAL"): st.session_state.mode = "entry"
with c3:
    if st.button("✉️ SEND REPORT"): send_email_report()

c4, c5, c6 = st.columns(3)
with c4:
    if st.button("🔄 RESET SYSTEM"):
        st.session_state.records = []; st.session_state.budget_money = 0.0
        st.session_state.leftover_money = 0.0; st.rerun()
with c5:
    if st.button("⬅️ DELETE LAST"):
        if st.session_state.records: st.session_state.records.pop(); st.rerun()
with c6:
    if st.button("💸 OTHER COSTS"): st.session_state.mode = "entry"

st.write("---")

# --- MAIN LOGIC ---
if st.session_state.mode == "funds":
    st.subheader("💰 FUND MANAGEMENT")
    new_budget = st.number_input("BUDGET MONEY (PHP)", value=st.session_state.budget_money)
    new_leftover = st.number_input("LEFTOVER MONEY (PHP)", value=st.session_state.leftover_money)
    if st.button("UPDATE TOTAL FUNDS"):
        st.session_state.budget_money = new_budget
        st.session_state.leftover_money = new_leftover
        # AUTOMATIC SWITCH:
        st.session_state.mode = "entry"
        st.rerun()
else:
    st.subheader("📝 NEW MATERIAL ENTRY")
    with st.form("entry_form", clear_on_submit=True):
        col_item, col_qty = st.columns([3, 1])
        with col_item:
            item = st.text_input("DESCRIPTION").upper()
        with col_qty:
            q = st.number_input("QTY", min_value=1, value=1)
        price = st.number_input("PRICE (PHP)", min_value=0.0)
        
        if st.form_submit_button("PROCESS TRANSACTION"):
            if item:
                st.session_state.records.append({
                    "Date": now.strftime("%Y-%m-%d"),
                    "Description": item,
                    "Qty": q,
                    "Unit Price": price,
                    "Total": q * price
                })
                # After transaction, stay in entry mode (already the case)
                st.rerun()

if st.session_state.records:
    st.write("### 📋 RECENT ENTRIES")
    st.table(pd.DataFrame(st.session_state.records))