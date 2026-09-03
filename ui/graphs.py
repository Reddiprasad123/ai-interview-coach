import plotly.graph_objects as go


def score_bar_chart(scores):
    """Bar chart for individual session scores per question."""

    colors = []
    for s in scores:
        if s >= 8:
            colors.append("#48bb78")
        elif s >= 6:
            colors.append("#63b3ed")
        elif s >= 4:
            colors.append("#f6e05e")
        else:
            colors.append("#fc8181")

    avg = round(sum(scores) / len(scores), 1)

    fig = go.Figure()

    # Bar trace
    fig.add_trace(go.Bar(
        x=[f"Q{i+1}" for i in range(len(scores))],
        y=scores,
        marker=dict(
            color=colors,
            line=dict(color="rgba(255,255,255,0.1)", width=1),
            opacity=0.9,
        ),
        text=[f"{s}/10" for s in scores],
        textposition="outside",
        textfont=dict(color="#e2e8f0", size=12, family="Inter"),
        hovertemplate=(
            "<b>%{x}</b><br>"
            "Score: <b>%{y} / 10</b><br>"
            "<extra></extra>"
        ),
        name="Score"
    ))

    # Average reference line
    fig.add_hline(
        y=avg,
        line_dash="dot",
        line_color="rgba(99,179,237,0.8)",
        line_width=2,
        annotation_text=f"  Avg: {avg}",
        annotation_position="right",
        annotation_font=dict(color="#63b3ed", size=12, family="Inter")
    )

    # Color legend annotation
    fig.add_annotation(
        x=0, y=10.8,
        xref="paper", yref="y",
        text=(
            "<span style='color:#48bb78'>■ Excellent (8-10)</span>  "
            "<span style='color:#63b3ed'>■ Good (6-7)</span>  "
            "<span style='color:#f6e05e'>■ Average (4-5)</span>  "
            "<span style='color:#fc8181'>■ Poor (0-3)</span>"
        ),
        showarrow=False,
        font=dict(size=10, family="Inter", color="#718096"),
        align="left"
    )

    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(255,255,255,0.02)",
        yaxis=dict(
            range=[0, 11.5],
            gridcolor="rgba(255,255,255,0.05)",
            color="#718096",
            tickfont=dict(size=11, family="Inter"),
            tickvals=[0, 2, 4, 6, 8, 10],
            title=dict(text="Score", font=dict(color="#4a5568", size=11))
        ),
        xaxis=dict(
            gridcolor="rgba(0,0,0,0)",
            color="#718096",
            tickfont=dict(size=12, family="Inter"),
            title=dict(text="Questions", font=dict(color="#4a5568", size=11))
        ),
        height=340,
        margin=dict(l=20, r=100, t=40, b=20),
        font=dict(family="Inter", color="#718096"),
        showlegend=False,
        hoverlabel=dict(
            bgcolor="#0a1220",
            bordercolor="#63b3ed",
            font=dict(color="#e2e8f0", family="Inter", size=13)
        ),
        bargap=0.35
    )

    return fig


def progress_line_chart(sessions):
    """Line chart showing score improvement across all sessions."""

    labels = [f"S{i+1}" for i in range(len(sessions))]
    scores = [s["avg_score"] for s in sessions]
    roles = [s["job_role"] for s in sessions]
    topics = [s["subcategory"] for s in sessions]
    dates = [
        s["created_at"].strftime("%d %b %Y") if s.get("created_at") else "—"
        for s in sessions
    ]

    dot_colors = [
        "#48bb78" if s >= 8 else "#63b3ed" if s >= 6 else "#f6e05e" if s >= 4 else "#fc8181"
        for s in scores
    ]

    fig = go.Figure()

    # Filled area under line
    fig.add_trace(go.Scatter(
        x=labels,
        y=scores,
        fill="tozeroy",
        fillcolor="rgba(99,179,237,0.06)",
        line=dict(color="rgba(0,0,0,0)"),
        showlegend=False,
        hoverinfo="skip"
    ))

    # Main line with glowing dots
    fig.add_trace(go.Scatter(
        x=labels,
        y=scores,
        mode="lines+markers+text",
        text=[f"{s}" for s in scores],
        textposition="top center",
        textfont=dict(color="#63b3ed", size=11, family="Inter"),
        line=dict(
            color="#63b3ed",
            width=2.5,
            shape="spline"
        ),
        marker=dict(
            size=14,
            color=dot_colors,
            line=dict(color="#050b18", width=3),
            symbol="circle"
        ),
        customdata=list(zip(roles, topics, dates)),
        hovertemplate=(
            "<b>%{x}</b><br>"
            "Score: <b>%{y}/10</b><br>"
            "Role: %{customdata[0]}<br>"
            "Topic: %{customdata[1]}<br>"
            "Date: %{customdata[2]}"
            "<extra></extra>"
        ),
        showlegend=False
    ))

    # Target line at 8
    fig.add_hline(
        y=8,
        line_dash="dot",
        line_color="rgba(72,187,120,0.3)",
        line_width=1.5,
        annotation_text="  Target: 8",
        annotation_position="right",
        annotation_font=dict(color="rgba(72,187,120,0.6)", size=11, family="Inter")
    )

    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(255,255,255,0.02)",
        yaxis=dict(
            range=[0, 11.5],
            gridcolor="rgba(255,255,255,0.05)",
            color="#718096",
            tickfont=dict(size=11, family="Inter"),
            tickvals=[0, 2, 4, 6, 8, 10],
            title=dict(text="Avg Score", font=dict(color="#4a5568", size=11))
        ),
        xaxis=dict(
            gridcolor="rgba(0,0,0,0)",
            color="#718096",
            tickfont=dict(size=11, family="Inter"),
            title=dict(text="Sessions", font=dict(color="#4a5568", size=11))
        ),
        height=320,
        margin=dict(l=20, r=100, t=20, b=20),
        font=dict(family="Inter", color="#718096"),
        showlegend=False,
        hoverlabel=dict(
            bgcolor="#0a1220",
            bordercolor="#63b3ed",
            font=dict(color="#e2e8f0", family="Inter", size=13)
        )
    )

    return fig


def role_bar_chart(sessions):
    """Horizontal bar chart showing average score per role."""

    role_data = {}
    for s in sessions:
        r = s["job_role"]
        if r not in role_data:
            role_data[r] = []
        role_data[r].append(s["avg_score"])

    role_names = list(role_data.keys())
    role_avgs = [round(sum(v) / len(v), 1) for v in role_data.values()]
    role_counts = [len(v) for v in role_data.values()]

    bar_colors = [
        "#48bb78" if s >= 8 else "#63b3ed" if s >= 6 else "#f6e05e" if s >= 4 else "#fc8181"
        for s in role_avgs
    ]

    fig = go.Figure()

    fig.add_trace(go.Bar(
        x=role_avgs,
        y=role_names,
        orientation="h",
        marker=dict(
            color=bar_colors,
            line=dict(color="rgba(255,255,255,0.08)", width=1),
            opacity=0.88
        ),
        text=[f"{a}/10  ({c} session{'s' if c > 1 else ''})" for a, c in zip(role_avgs, role_counts)],
        textposition="outside",
        textfont=dict(color="#a0aec0", size=11, family="Inter"),
        hovertemplate=(
            "<b>%{y}</b><br>"
            "Avg Score: <b>%{x}/10</b><br>"
            "<extra></extra>"
        ),
        name=""
    ))

    # Target reference
    fig.add_vline(
        x=8,
        line_dash="dot",
        line_color="rgba(72,187,120,0.35)",
        line_width=1.5,
        annotation_text="Target",
        annotation_position="top",
        annotation_font=dict(color="rgba(72,187,120,0.6)", size=10, family="Inter")
    )

    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(255,255,255,0.02)",
        xaxis=dict(
            range=[0, 12],
            gridcolor="rgba(255,255,255,0.05)",
            color="#718096",
            tickfont=dict(size=11, family="Inter"),
            tickvals=[0, 2, 4, 6, 8, 10],
            title=dict(text="Average Score", font=dict(color="#4a5568", size=11))
        ),
        yaxis=dict(
            gridcolor="rgba(0,0,0,0)",
            color="#718096",
            tickfont=dict(size=11, family="Inter")
        ),
        height=max(280, len(role_names) * 52),
        margin=dict(l=20, r=160, t=20, b=20),
        font=dict(family="Inter", color="#718096"),
        showlegend=False,
        hoverlabel=dict(
            bgcolor="#0a1220",
            bordercolor="#63b3ed",
            font=dict(color="#e2e8f0", family="Inter", size=13)
        ),
        bargap=0.3
    )

    return fig