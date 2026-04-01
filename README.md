# Digital Marketing Dashboard

A comprehensive Streamlit dashboard for digital marketing analytics with paid ads, SEO, email marketing, and funnel analytics.

## Features

- **Paid Advertising**: Impressions, clicks, conversions, spend vs revenue, campaign performance, budget allocation
- **SEO Analytics**: Organic traffic, bounce rate, backlinks growth, page speed monitoring
- **Email Marketing**: Open rates, click rates, subscriber growth trends
- **Conversion Funnel**: Visual funnel with stage-by-stage drop-off analysis

## Quick Start

```bash
cd ~/portfolio-products/04-digital-marketing/marketing-dashboard
streamlit run app.py
```

## Requirements

- Python 3.9+
- Streamlit
- Pandas
- NumPy
- Plotly

Install dependencies:
```bash
pip install -r requirements.txt
```

## Data

The dashboard uses realistic mock data spanning Jan 2024 - Mar 2025 with:
- Daily advertising metrics across 4 campaign types
- SEO performance indicators
- Email campaign statistics
- Conversion funnel stages

## Navigation

Use the date range selector to filter data by time period. Each section has interactive tabs for different views and metrics.
