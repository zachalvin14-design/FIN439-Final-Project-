"""Shared chart and dashboard styling."""
import streamlit as st

NAVY = "#17304C"
SLATE = "#496583"
GOLD = "#967631"
SERIES = [NAVY, "#526F91", GOLD, "#436C69", "#775467", "#43617A"]


def plot(figure):
    figure.update_layout(
        template="plotly_white",
        font=dict(family="Inter, -apple-system, BlinkMacSystemFont, sans-serif", color=NAVY, size=13),
        colorway=SERIES,
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        margin=dict(l=20, r=24, t=60, b=25),
        legend=dict(orientation="h", y=-0.23, x=0),
        title_font=dict(size=18, color=NAVY),
        hoverlabel=dict(bgcolor=NAVY, font_color="#FFFFFF"),
    )
    figure.update_xaxes(gridcolor="#E4EAF1", zerolinecolor="#D7E0E9", automargin=True)
    figure.update_yaxes(gridcolor="#E4EAF1", zerolinecolor="#D7E0E9", automargin=True)
    st.plotly_chart(figure, theme=None, config={"displaylogo": False})


def brand():
    st.markdown(
        """
        <style>
        .block-container {max-width: 1320px; padding-top: 2.6rem;}
        [data-testid="stMetricLabel"] {color: #425975;}
        [data-testid="stMetricLabel"] p {white-space: normal;}
        [data-testid="stMetricValue"] {color: #17304C; font-variant-numeric: tabular-nums;}
        [data-testid="stMetric"] {border-color: #DCE4ED; min-width: 0;}
        .meridian-brand {background: #142B45; border-radius: 14px; padding: 1.4rem 1.7rem;
                         border-top: 3px solid #B99C56; margin-bottom: 0.4rem;}
        .meridian-brand h1 {color: #FFFFFF; font-size: clamp(1.35rem, 3vw, 2.15rem);
                            padding: 0; margin: 0 0 0.4rem;}
        .meridian-brand p {color: #E5CC91; margin: 0;}
        @media (max-width: 700px) {
          [data-testid="stHorizontalBlock"] {flex-wrap: wrap;}
          [data-testid="stColumn"] {min-width: min(100%, 12rem);}
          [data-testid="stMetricValue"] {font-size: clamp(1.2rem, 4.5vw, 1.8rem);}
          .meridian-brand {padding: 1rem;}
        }
        </style>
        <div class="meridian-brand">
          <h1>MERIDIAN | Integrated Financial Intelligence</h1>
          <p>Corporate Valuation • Portfolio Strategy • Committee Decision Support</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def metrics(*cards):
    for column, (label, value) in zip(st.columns(len(cards)), cards):
        column.metric(label, value, border=True)
