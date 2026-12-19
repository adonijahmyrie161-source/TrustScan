import streamlit as st
import requests

st.set_page_config(
    page_title="TrustScan | Solana Security",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- DESIGN ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.stApp {
    background: #090b10;
    color: #f4f5f7;
    font-family: 'Inter', sans-serif;
}

header[data-testid="stHeader"] {
    background: transparent;
}

section[data-testid="stSidebar"] {
    background: #0e1118;
    border-right: 1px solid #242936;
}

section[data-testid="stSidebar"] h1 {
    color: #ff9d42;
    font-weight: 800;
}

h1, h2, h3 {
    color: #f5f6fa !important;
    font-weight: 700 !important;
}

p, label {
    color: #aeb6c5;
}

div[data-testid="stMetric"] {
    background: linear-gradient(145deg, #171d29, #10141d);
    border: 1px solid #293244;
    padding: 22px;
    border-radius: 14px;
}

div[data-testid="stMetricLabel"] {
    color: #9ba8ba;
}

div[data-testid="stMetricValue"] {
    color: #ffad5c;
    font-weight: 800;
}

.stButton > button {
    background: linear-gradient(90deg, #ff8b35, #ffb45c);
    color: #111111;
    border: none;
    border-radius: 9px;
    font-weight: 800;
    min-height: 44px;
    width: 100%;
}

.stButton > button:hover {
    background: #ffc17c;
    color: #111111;
}

input {
    background-color: #151b27 !important;
    color: white !important;
}

div[data-testid="stTextInput"] input {
    border: 1px solid #344157;
    border-radius: 9px;
}

hr {
    border-color: #283142;
}

div[data-testid="stAlert"] {
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)


# ---------- SIDEBAR ----------
st.sidebar.title("🛡️ TRUSTSCAN")
st.sidebar.caption("SOLANA SECURITY TERMINAL")
st.sidebar.divider()

page = st.sidebar.radio(
    "NAVIGATION",
    ["Dashboard", "Token Scanner", "Reports", "Alerts", "Settings"]
)

st.sidebar.divider()
st.sidebar.caption("TrustScan v1.0")
st.sidebar.caption("Market data powered by DexScreener")


# ---------- DASHBOARD ----------
st.title("TrustScan")
st.caption("SOLANA TOKEN SECURITY & ANALYTICS")

if page == "Dashboard":

    st.subheader("Global Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Smart Contract Scans", "0")
    col2.metric("Tokens Analyzed", "0")
    col3.metric("Risk Alerts", "0")

    st.divider()

    st.subheader("Token Scanner")

    address = st.text_input(
        "Solana Token Contract Address",
        placeholder="Paste token address here..."
    )

    scan = st.button("🔍  SCAN TOKEN")

    if scan:

        if not address.strip():
            st.warning("Please enter a token address.")

        else:
            with st.spinner("Retrieving token market data..."):

                try:
                    url = (
                        "https://api.dexscreener.com/latest/dex/tokens/"
                        + address.strip()
                    )

                    response = requests.get(url, timeout=15)
                    response.raise_for_status()

                    data = response.json()
                    pairs = data.get("pairs") or []

                    pairs = [
                        p for p in pairs
                        if p.get("chainId") == "solana"
                    ]

                    if not pairs:
                        st.error("No Solana trading pairs found.")

                    else:
                        pair = max(
                            pairs,
                            key=lambda p: (
                                p.get("liquidity", {}).get("usd") or 0
                            )
                        )

                        name = pair.get("baseToken", {}).get("name", "Unknown")
                        symbol = pair.get("baseToken", {}).get("symbol", "N/A")
                        liquidity = pair.get("liquidity", {}).get("usd") or 0
                        volume = pair.get("volume", {}).get("h24") or 0
                        market_cap = pair.get("marketCap") or 0
                        price = pair.get("priceUsd", "N/A")

                        st.success("Market data retrieved successfully.")

                        st.subheader(f"{name}  ({symbol})")

                        a, b, c = st.columns(3)

                        a.metric("Liquidity", f"${liquidity:,.2f}")
                        b.metric("24H Volume", f"${volume:,.2f}")
                        c.metric("Market Cap", f"${market_cap:,.2f}")

                        st.divider()

                        st.subheader("Token Overview")

                        x, y = st.columns(2)

                        x.write("**Token Name**")
                        x.write(name)

                        y.write("**Token Symbol**")
                        y.write(symbol)

                        x.write("**Current Price**")
                        x.write(f"${price}")

                        y.write("**Network**")
                        y.write("Solana")

                        st.divider()

                        st.subheader("Liquidity Analysis")

                        if liquidity < 5000:
                            st.error("LOW LIQUIDITY: Increased liquidity risk.")
                        elif liquidity < 20000:
                            st.warning("MODERATE LIQUIDITY: Review carefully.")
                        else:
                            st.success("Higher liquidity level detected.")

                        st.caption(
                            "Liquidity is a market metric, not proof of token safety."
                        )

                        st.subheader("Market Activity")

                        st.write(f"24-hour trading volume: ${volume:,.2f}")

                        if volume == 0:
                            st.warning("No 24-hour volume reported.")
                        else:
                            st.info("24-hour trading activity reported.")

                        st.caption(
                            "This scan does not yet verify liquidity locks, "
                            "mint authority, freeze authority, or developer wallets."
                        )

                except requests.RequestException as error:
                    st.error(f"API connection error: {error}")


# ---------- TOKEN SCANNER ----------
elif page == "Token Scanner":

    st.subheader("Token Scanner")
    st.write("Scan a Solana token using its contract address.")
    st.info("Open the Dashboard to perform a market-data scan.")


# ---------- REPORTS ----------
elif page == "Reports":

    st.subheader("Scan Reports")
    st.info("Scan history will be added in a future update.")


# ---------- ALERTS ----------
elif page == "Alerts":

    st.subheader("Security Alerts")
    st.info("Automated security alerts are not enabled yet.")


# ---------- SETTINGS ----------
elif page == "Settings":

    st.subheader("Settings")
    st.write("TrustScan configuration")
    st.write("Version: 1.0")
    st.write("Network: Solana")
    st.write("Market Data: DexScreener")