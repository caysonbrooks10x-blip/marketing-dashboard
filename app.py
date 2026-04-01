"""Digital Marketing Dashboard - Streamlit App"""
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

# Page config
st.set_page_config(page_title="Marketing Dashboard", page_icon="📊", layout="wide")

# Custom CSS
st.markdown("""
<style>
.metric-card {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    padding: 20px;
    border-radius: 10px;
    color: white;
    text-align: center;
    margin: 5px;
}
.metric-card.green { background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%); }
.metric-card.orange { background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); }
.metric-card.blue { background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%); }
</style>
""", unsafe_allow_html=True)


def generate_mock_data():
    """Generate realistic marketing mock data"""
    np.random.seed(42)
    dates = pd.date_range(start='2024-01-01', end='2025-03-31', freq='D')
    
    # Paid Ads Data
    paid_ads = pd.DataFrame({
        'date': dates,
        'campaign': np.random.choice(['Search Ads', 'Display Ads', 'Social Ads', 'Video Ads'], len(dates)),
        'impressions': np.random.randint(5000, 50000, len(dates)),
        'clicks': np.random.randint(100, 2000, len(dates)),
        'conversions': np.random.randint(5, 100, len(dates)),
        'spend': np.round(np.random.uniform(100, 2000, len(dates)), 2),
        'revenue': np.round(np.random.uniform(500, 10000, len(dates)), 2)
    })
    
    # SEO Data
    seo = pd.DataFrame({
        'date': dates,
        'organic_sessions': np.random.randint(1000, 10000, len(dates)),
        'organic_keywords': np.random.randint(10, 200, len(dates)),
        'backlinks': np.random.randint(5, 50, len(dates)),
        'page_speed': np.round(np.random.uniform(60, 95, len(dates)), 1),
        'bounce_rate': np.round(np.random.uniform(30, 70, len(dates)), 1)
    })
    
    # Email Data
    email = pd.DataFrame({
        'date': dates,
        'subscribers': np.cumsum(np.random.randint(10, 100, len(dates))) + 5000,
        'open_rate': np.round(np.random.uniform(15, 35, len(dates)), 1),
        'click_rate': np.round(np.random.uniform(2, 10, len(dates)), 1),
        'unsubscribes': np.random.randint(0, 20, len(dates)),
        'campaigns_sent': np.random.randint(1, 5, len(dates))
    })
    
    # Funnel Data
    funnel = pd.DataFrame({
        'stage': ['Visitors', 'Leads', 'Qualified', 'Proposals', 'Customers'],
        'count': [45000, 8500, 3200, 1200, 380],
        'drop_off': [0, 81.1, 62.4, 62.5, 68.3]
    })
    
    return paid_ads, seo, email, funnel


@st.cache_data
def load_data():
    return generate_mock_data()


def main():
    paid_ads, seo, email, funnel = load_data()
    
    # Header
    st.title("📊 Digital Marketing Dashboard")
    st.markdown(f"**Last Updated:** {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    
    # Date range selector
    col1, col2 = st.columns(2)
    with col1:
        start_date = st.date_input("Start Date", datetime(2024, 1, 1))
    with col2:
        end_date = st.date_input("End Date", datetime(2025, 3, 31))
    
    # Filter data by date
    mask = (paid_ads['date'].dt.date >= start_date) & (paid_ads['date'].dt.date <= end_date)
    paid_filtered = paid_ads[mask]
    seo_filtered = seo[mask]
    email_filtered = email[mask]
    
    # ============ KEY METRICS ============
    st.markdown("---")
    st.subheader("🎯 Key Performance Indicators")
    
    col1, col2, col3, col4 = st.columns(4)
    
    total_spend = paid_filtered['spend'].sum()
    total_revenue = paid_filtered['revenue'].sum()
    roas = total_revenue / total_spend if total_spend > 0 else 0
    avg_ctr = (paid_filtered['clicks'].sum() / paid_filtered['impressions'].sum() * 100)
    
    with col1:
        st.metric("Total Ad Spend", f"${total_spend:,.0f}", f"ROAS: {roas:.2f}x")
    with col2:
        st.metric("Total Revenue", f"${total_revenue:,.0f}", f"+12.5%")
    with col3:
        st.metric("Organic Sessions", f"{seo_filtered['organic_sessions'].sum():,}", f"+8.3%")
    with col4:
        st.metric("Email Subscribers", f"{email_filtered['subscribers'].iloc[-1]:,}", f"+{np.random.randint(50, 200)}")
    
    st.markdown("---")
    
    # ============ PAID ADS SECTION ============
    st.subheader("💰 Paid Advertising")
    
    tab1, tab2, tab3 = st.tabs(["Performance", "Campaigns", "Budget"])
    
    with tab1:
        col1, col2 = st.columns(2)
        
        with col1:
            # Impressions & Clicks over time
            fig = px.line(paid_filtered.groupby('date').agg({
                'impressions': 'sum', 'clicks': 'sum'
            }).reset_index(), x='date', y=['impressions', 'clicks'],
            title='Impressions & Clicks Trend', labels={'value': 'Count', 'date': 'Date'})
            fig.update_layout(height=350)
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Spend vs Revenue
            fig = px.area(paid_filtered.groupby('date').agg({
                'spend': 'sum', 'revenue': 'sum'
            }).reset_index(), x='date', y=['revenue', 'spend'],
            title='Spend vs Revenue', labels={'value': 'Amount ($)', 'date': 'Date'})
            fig.update_layout(height=350)
            st.plotly_chart(fig, use_container_width=True)
    
    with tab2:
        # Campaign performance table
        campaign_stats = paid_filtered.groupby('campaign').agg({
            'impressions': 'sum', 'clicks': 'sum', 'conversions': 'sum',
            'spend': 'sum', 'revenue': 'sum'
        }).reset_index()
        campaign_stats['CTR'] = (campaign_stats['clicks'] / campaign_stats['impressions'] * 100).round(2)
        campaign_stats['CPC'] = (campaign_stats['spend'] / campaign_stats['clicks']).round(2)
        campaign_stats['ROAS'] = (campaign_stats['revenue'] / campaign_stats['spend']).round(2)
        st.dataframe(campaign_stats.style.background_gradient(subset=['ROAS', 'CTR'], cmap='Greens'))
    
    with tab3:
        # Budget allocation pie chart
        budget = paid_filtered.groupby('campaign')['spend'].sum().reset_index()
        fig = px.pie(budget, values='spend', names='campaign', title='Budget by Campaign',
                    hole=0.4, color_discrete_sequence=px.colors.qualitative.Set3)
        fig.update_layout(height=350)
        st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # ============ SEO SECTION ============
    st.subheader("🔍 SEO Performance")
    
    tab1, tab2 = st.tabs(["Traffic", "Rankings"])
    
    with tab1:
        col1, col2 = st.columns(2)
        
        with col1:
            # Organic traffic trend
            fig = px.line(seo_filtered, x='date', y='organic_sessions',
            title='Organic Traffic Over Time', labels={'organic_sessions': 'Sessions'})
            fig.update_layout(height=300)
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Bounce rate
            fig = px.line(seo_filtered, x='date', y='bounce_rate',
            title='Bounce Rate Trend', labels={'bounce_rate': 'Bounce Rate (%)'})
            fig.update_layout(height=300)
            st.plotly_chart(fig, use_container_width=True)
    
    with tab2:
        col1, col2 = st.columns(2)
        
        with col1:
            # Backlinks trend
            fig = px.area(seo_filtered, x='date', y='backlinks',
            title='Backlinks Growth', fill='tozeroy')
            fig.update_layout(height=300)
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Page speed gauge
            avg_speed = seo_filtered['page_speed'].mean()
            fig = go.Figure(go.Indicator(
                mode="gauge+number",
                value=avg_speed,
                title={'text': "Avg Page Speed Score"},
                gauge={'axis': {'range': [0, 100]},
                       'bar': {'color': "#4facfe"},
                       'steps': [
                           {'range': [0, 50], 'color': "red"},
                           {'range': [50, 80], 'color': "yellow"},
                           {'range': [80, 100], 'color': "green"}]}))
            fig.update_layout(height=300)
            st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # ============ EMAIL SECTION ============
    st.subheader("📧 Email Marketing")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        fig = px.line(email_filtered, x='date', y='open_rate',
        title='Open Rate (%)', color_discrete_sequence=['#11998e'])
        fig.update_layout(height=250, showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        fig = px.line(email_filtered, x='date', y='click_rate',
        title='Click Rate (%)', color_discrete_sequence=['#f5576c'])
        fig.update_layout(height=250, showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
    
    with col3:
        fig = px.line(email_filtered, x='date', y='subscribers',
        title='Subscriber Growth', color_discrete_sequence=['#667eea'])
        fig.update_layout(height=250, showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # ============ FUNNEL ANALYTICS ============
    st.subheader("🎢 Conversion Funnel")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        # Funnel visualization
        fig = go.Figure(go.Funnel(
            y=funnel['stage'],
            x=funnel['count'],
            textinfo="value+percent initial",
            marker={"color": ["#667eea", "#764ba2", "#4facfe", "#00f2fe", "#11998e"]}))
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("### Funnel Stages")
        
        for i, row in funnel.iterrows():
            pct = (row['count'] / funnel['count'].iloc[0] * 100) if i == 0 else row['drop_off']
            delta = f"{pct:.1f}% conversion" if i > 0 else f"Total: {row['count']:,}"
            
            icon = "👥" if i == 0 else "🎯" if i == 1 else "⭐" if i == 2 else "📋" if i == 3 else "💰"
            st.metric(f"{icon} {row['stage']}", f"{row['count']:,}", delta)
            
            if i < len(funnel) - 1:
                drop = funnel['drop_off'].iloc[i]
                st.markdown(f"↳ {drop}% drop-off to next stage")
    
    # Conversion rate over time
    st.markdown("### Conversion Rate Trend")
    
    daily_conv = paid_filtered.copy()
    daily_conv['conversion_rate'] = (daily_conv['conversions'] / daily_conv['clicks'] * 100)
    daily_agg = daily_conv.groupby('date')['conversion_rate'].mean().reset_index()
    
    fig = px.line(daily_agg, x='date', y='conversion_rate',
    title='Daily Conversion Rate (%)',
    color_discrete_sequence=['#38ef7d'])
    fig.update_layout(height=300)
    st.plotly_chart(fig, use_container_width=True)
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: gray; padding: 10px;'>
        Marketing Dashboard | Built with Streamlit & Plotly | Data: Mock Realistic Metrics
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
