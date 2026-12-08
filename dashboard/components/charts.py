import altair as alt
import pandas as pd

from components.theme import (
    COLORS,
    CHART_PALETTE,
    chart_theme
)


def donut_chart(data, category, value, title):
    if data.empty:
        return None

    chart = alt.Chart(data).mark_arc(
        innerRadius=75,
        outerRadius=125,
        stroke="#101E30",
        strokeWidth=3
    ).encode(
        theta=alt.Theta(field=value, type="quantitative"),
        color=alt.Color(
            field=category,
            type="nominal",
            scale=alt.Scale(range=CHART_PALETTE),
            legend=alt.Legend(orient="bottom")
        ),
        tooltip=[
            alt.Tooltip(category, title="Category"),
            alt.Tooltip(value, title="Count", format=",")
        ]
    ).properties(
        title=title,
        height=300
    )

    return chart_theme(chart)


def bar_chart(data, category, value, title, color=None):
    if data.empty:
        return None

    chart = alt.Chart(data).mark_bar(
        cornerRadiusEnd=5,
        color=color or COLORS["teal"]
    ).encode(
        x=alt.X(
            field=value,
            type="quantitative",
            title=None
        ),
        y=alt.Y(
            field=category,
            type="nominal",
            sort="-x",
            title=None
        ),
        tooltip=[
            alt.Tooltip(category, title="Category"),
            alt.Tooltip(value, title="Value", format=",.2f")
        ]
    ).properties(
        title=title,
        height=300
    )

    return chart_theme(chart)


def line_chart(data, x, y, title, color=None):
    if data.empty:
        return None

    chart = alt.Chart(data).mark_line(
        point=alt.OverlayMarkDef(
            filled=True,
            size=65
        ),
        strokeWidth=3,
        color=color or COLORS["blue"]
    ).encode(
        x=alt.X(field=x, type="ordinal", title=None),
        y=alt.Y(field=y, type="quantitative", title=None),
        tooltip=[
            alt.Tooltip(x, title="Period"),
            alt.Tooltip(y, title="Value", format=",.2f")
        ]
    ).properties(
        title=title,
        height=300
    )

    return chart_theme(chart)


def heatmap_chart(data, x, y, value, title):
    if data.empty:
        return None

    chart = alt.Chart(data).mark_rect(
        cornerRadius=2
    ).encode(
        x=alt.X(field=x, type="nominal", title=None),
        y=alt.Y(field=y, type="nominal", title=None),
        color=alt.Color(
            field=value,
            type="quantitative",
            scale=alt.Scale(
                domain=[-1, 0, 1],
                range=["#E87979", "#17283D", "#28C7B7"]
            ),
            legend=alt.Legend(title="Correlation")
        ),
        tooltip=[
            alt.Tooltip(x, title="Feature X"),
            alt.Tooltip(y, title="Feature Y"),
            alt.Tooltip(value, title="Correlation", format=".3f")
        ]
    ).properties(
        title=title,
        height=420
    )

    return chart_theme(chart)


