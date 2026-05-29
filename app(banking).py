import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------- PAGE SETTINGS ----------------

st.set_page_config(
    page_title="AI Financial Fraud Dashboard",
    page_icon="💳",
    layout="wide"
)

# ---------------- LOAD DATA ----------------

data = pd.read_csv("banking_transactions.csv")

# ---------------- SIDEBAR ----------------

st.sidebar.image(
    "https://cdn-icons-png.flaticon.com/512/3135/3135715.png",
    width=120
)

st.sidebar.title("Bank Fraud System")

menu = st.sidebar.selectbox(
    "Navigation",
    ["Dashboard", "Fraud Prediction", "Analytics"]
)

st.sidebar.info(
    "AI-Based Financial Fraud Detection System"
)

# ---------------- DASHBOARD PAGE ----------------

if menu == "Dashboard":

    st.title("💳 AI Financial Fraud Detection Dashboard")

    st.markdown(
        "Monitor banking transactions and identify fraudulent activities easily."
    )

    st.markdown("---")

    # ---------------- KPI CALCULATIONS ----------------

    total_transactions = len(data)

    fraud_transactions = len(
        data[data['fraud_flag'] == True]
    )

    genuine_transactions = len(
        data[data['fraud_flag'] == False]
    )

    avg_amount = round(
        data['transaction_amount'].mean(),
        2
    )

    highest_transaction = round(
        data['transaction_amount'].max(),
        2
    )

    # ---------------- KPI CARDS ----------------

    col1, col2, col3, col4, col5 = st.columns(5)

    col1.metric(
        "Total Transactions",
        total_transactions
    )

    col2.metric(
        "Fraud Cases",
        fraud_transactions
    )

    col3.metric(
        "Genuine Cases",
        genuine_transactions
    )

    col4.metric(
        "Average Amount",
        f"${avg_amount}"
    )

    col5.metric(
        "Highest Transaction",
        f"${highest_transaction}"
    )

    st.markdown("---")

    # ---------------- FIRST ROW CHARTS ----------------

    chart1, chart2 = st.columns(2)

    # ---------------- FRAUD VS GENUINE PIE CHART ----------------

    fraud_data = pd.DataFrame({
        "Transaction Type": ["Fraud", "Genuine"],
        "Count": [
            fraud_transactions,
            genuine_transactions
        ]
    })

    pie_chart = px.pie(
        fraud_data,
        names="Transaction Type",
        values="Count",
        title="Fraud vs Genuine Transactions",
        color_discrete_sequence=[
            "#ff4b4b",
            "#00cc96"
        ]
    )

    chart1.plotly_chart(
        pie_chart,
        use_container_width=True
    )

    # ---------------- DEVICE RISK SCORE ANALYSIS ----------------

    # Create Risk Categories
    data['Risk Category'] = pd.cut(
        data['device_risk_score'],
        bins=[0, 30, 70, 100],
        labels=[
            'Low Risk',
            'Medium Risk',
            'High Risk'
        ]
    )

    # Count Risk Categories
    risk_counts = data['Risk Category'].value_counts().reset_index()

    risk_counts.columns = [
        'Risk Level',
        'Transactions'
    ]

    # Risk Bar Chart
    risk_chart = px.bar(
        risk_counts,
        x='Risk Level',
        y='Transactions',
        color='Risk Level',
        text='Transactions',
        title='Device Risk Score Analysis'
    )

    risk_chart.update_layout(
        xaxis_title="Risk Levels",
        yaxis_title="Number of Transactions",
        title_x=0.25
    )

    chart2.plotly_chart(
        risk_chart,
        use_container_width=True
    )

    st.markdown("---")

    # ---------------- TRANSACTION AMOUNT DISTRIBUTION ----------------

    st.subheader("💰 Transaction Amount Distribution")

    # Create Transaction Categories
    data['Transaction Category'] = pd.cut(
        data['transaction_amount'],
        bins=[0, 1000, 10000, 50000, 100000],
        labels=[
            'Small',
            'Medium',
            'Large',
            'Very Large'
        ]
    )

    # Count Categories
    amount_counts = data['Transaction Category'].value_counts().reset_index()

    amount_counts.columns = [
        'Transaction Size',
        'Count'
    ]

    # Horizontal Bar Chart
    amount_chart = px.bar(
        amount_counts,
        x='Count',
        y='Transaction Size',
        orientation='h',
        color='Transaction Size',
        text='Count',
        title='Transaction Amount Category Analysis'
    )

    amount_chart.update_layout(
        xaxis_title="Number of Transactions",
        yaxis_title="Transaction Categories",
        title_x=0.25
    )

    st.plotly_chart(
        amount_chart,
        use_container_width=True
    )

    st.markdown("---")

    # ---------------- FRAUD TRANSACTION ANALYSIS ----------------

    st.subheader("🚨 Fraud Transactions Across Risk Levels")

    # Create Fraud Status Labels
    data['Fraud Status'] = data['fraud_flag'].replace({
        True: 'Fraud',
        False: 'Genuine'
    })

    # Count Fraud Transactions
    fraud_risk_data = data.groupby(
        ['Risk Category', 'Fraud Status']
    ).size().reset_index(name='Transaction Count')

    # Fraud Analysis Chart
    fraud_chart = px.bar(
        fraud_risk_data,
        x='Risk Category',
        y='Transaction Count',
        color='Fraud Status',
        barmode='group',
        text='Transaction Count',
        title='Fraud and Genuine Transactions by Risk Level',
        color_discrete_sequence=[
            '#ff4b4b',
            '#00cc96'
        ]
    )

    fraud_chart.update_layout(
        xaxis_title='Risk Levels',
        yaxis_title='Number of Transactions',
        title_x=0.20
    )

    st.plotly_chart(
        fraud_chart,
        use_container_width=True
    )

    st.markdown("---")

    # ---------------- DATA TABLE ----------------

    st.subheader("📄 Banking Transaction Records")

    st.dataframe(
        data.head(15),
        use_container_width=True
    )

# ---------------- FRAUD PREDICTION PAGE ----------------

elif menu == "Fraud Prediction":

    st.title("🚨 Fraud Prediction System")

    st.markdown(
        "Enter transaction details to predict fraudulent activity."
    )

    st.markdown("---")

    # ---------------- INPUT SECTION ----------------

    transaction_amount = st.number_input(
        "Transaction Amount",
        min_value=0.0,
        value=1000.0
    )

    risk_level = st.selectbox(
        "Risk Level",
        ["Low", "Medium", "High"]
    )

    failed_logins = st.slider(
        "Failed Login Attempts",
        0,
        10,
        1
    )

    st.markdown("")

    # ---------------- PREDICTION BUTTON ----------------

    if st.button("Predict Fraud"):

        fraud_probability = 20

        if transaction_amount > 20000:
            fraud_probability += 40

        if risk_level == "High":
            fraud_probability += 30

        elif risk_level == "Medium":
            fraud_probability += 15

        if failed_logins > 5:
            fraud_probability += 20

        # Limit Maximum Probability
        fraud_probability = min(
            fraud_probability,
            100
        )

        st.markdown("---")

        # ---------------- RESULT SECTION ----------------

        st.subheader("📊 Prediction Result")

        st.progress(fraud_probability)

        st.write(
            f"Fraud Probability: {fraud_probability}%"
        )

        if fraud_probability >= 70:

            st.error(
                "⚠ Fraudulent Transaction Detected"
            )

        elif fraud_probability >= 40:

            st.warning(
                "⚠ Medium Risk Transaction"
            )

        else:

            st.success(
                "✅ Genuine Transaction"
            )

# ---------------- ANALYTICS PAGE ----------------

elif menu == "Analytics":

    st.title("📊 Advanced Transaction Analytics")

    st.markdown("---")
    
     # ---------------- CREATE FRAUD STATUS COLUMN ----------------

    data['Fraud Status'] = data['fraud_flag'].replace({
        True: 'Fraud',
        False: 'Genuine'
    })

    # ---------------- FRAUD SUMMARY ----------------

    fraud_summary = data['fraud_flag'].value_counts().reset_index()

    fraud_summary.columns = [
        'Fraud Status',
        'Count'
    ]

    fraud_summary['Fraud Status'] = fraud_summary[
        'Fraud Status'
    ].replace({
        True: 'Fraud',
        False: 'Genuine'
    })

    # Fraud Summary Chart
    analytics_chart = px.bar(
        fraud_summary,
        x='Fraud Status',
        y='Count',
        color='Fraud Status',
        text='Count',
        title='Fraud Transaction Summary'
    )

    st.plotly_chart(
        analytics_chart,
        use_container_width=True
    )

    st.markdown("---")

    # ---------------- DEVICE RISK SCORE COMPARISON ----------------

st.subheader("📱 Device Risk Score Comparison")

st.markdown(
    "This dashboard explains how transactions are distributed across different risk levels."
)

# ---------------- CREATE RISK LEVELS ----------------

data['Risk_Level'] = pd.cut(
    data['device_risk_score'],
    bins=[0, 30, 70, 100],
    labels=[
        'Low Risk',
        'Medium Risk',
        'High Risk'
    ]
)

# ---------------- COUNT RISK LEVELS ----------------

risk_level_data = data['Risk_Level'].value_counts().reset_index()

risk_level_data.columns = [
    'Risk Level',
    'Transaction Count'
]

# ---------------- SORT RISK LEVELS ----------------

risk_order = [
    'Low Risk',
    'Medium Risk',
    'High Risk'
]

risk_level_data['Risk Level'] = pd.Categorical(
    risk_level_data['Risk Level'],
    categories=risk_order,
    ordered=True
)

risk_level_data = risk_level_data.sort_values(
    'Risk Level'
)

# ---------------- CREATE TWO COLUMNS ----------------

chart1, chart2 = st.columns(2)

# ---------------- DONUT CHART ----------------

donut_chart = px.pie(
    risk_level_data,
    names='Risk Level',
    values='Transaction Count',
    hole=0.5,
    title='Risk Level Distribution',
    color='Risk Level',
    color_discrete_map={
        'Low Risk': '#00cc96',
        'Medium Risk': '#FFA500',
        'High Risk': '#ff4b4b'
    }
)

donut_chart.update_traces(
    textinfo='percent+label'
)

donut_chart.update_layout(
    title_x=0.2,
    height=500
)

chart1.plotly_chart(
    donut_chart,
    use_container_width=True
)

# ---------------- BAR CHART ----------------

bar_chart = px.bar(
    risk_level_data,
    x='Risk Level',
    y='Transaction Count',
    color='Risk Level',
    text='Transaction Count',
    title='Transactions by Risk Level',
    color_discrete_map={
        'Low Risk': '#00cc96',
        'Medium Risk': '#FFA500',
        'High Risk': '#ff4b4b'
    }
)

bar_chart.update_traces(
    textposition='outside'
)

bar_chart.update_layout(
    xaxis_title='Risk Category',
    yaxis_title='Transaction Count',
    title_x=0.25,
    height=500
)

chart2.plotly_chart(
    bar_chart,
    use_container_width=True
)

st.markdown("---")

# ---------------- RISK LEVEL INFORMATION ----------------

st.subheader("📘 Understanding Risk Levels")

col1, col2, col3 = st.columns(3)

col1.success(
    "🟢 LOW RISK\n\nTransactions with safe banking behavior and very low fraud possibility."
)

col2.warning(
    "🟠 MEDIUM RISK\n\nTransactions showing moderate suspicious activity."
)

col3.error(
    "🔴 HIGH RISK\n\nTransactions with high fraud probability and risky behavior."
)

st.markdown("---")

# ---------------- DATASET PREVIEW ----------------

st.subheader("📄 Dataset Preview")

st.dataframe(
    data.tail(20),
    use_container_width=True
)