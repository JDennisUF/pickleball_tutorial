import streamlit as st
import plotly.graph_objects as go

st.set_page_config(page_title="Pickleball 101", page_icon="PB", layout="wide")

st.title("Pickleball 101: Interactive Guide")
st.caption("Learn the essentials of pickleball through rules, visuals, and a point-by-point animation.")

st.sidebar.header("Quick Start")
st.sidebar.markdown(
    """
    1. Read through the rules overview.
    2. Study the court layout.
    3. Replay the sample rally to visualize movement.
    """
)

st.sidebar.subheader("Pickleball Essentials")
st.sidebar.markdown(
    """
    - Court: 44' x 20' doubles surface
    - Non-volley zone ("kitchen"): 7' from the net on each side
    - Serving: underhand, diagonal, start on the right-hand court
    - Scoring: only the serving side scores, games to 11 (win by 2)
    """
)


def build_court_diagram() -> go.Figure:
    court_length = 44
    court_width = 20
    nvz_depth = 7

    fig = go.Figure()

    # Outer court
    fig.add_shape(type="rect", x0=0, y0=0, x1=court_length, y1=court_width, line=dict(color="#1f77b4", width=3))

    # Net
    fig.add_shape(type="line", x0=court_length / 2, y0=0, x1=court_length / 2, y1=court_width, line=dict(color="#d62728", width=4))

    # Non-volley zones
    left_nvz = court_length / 2 - nvz_depth
    right_nvz = court_length / 2 + nvz_depth
    fig.add_shape(type="rect", x0=left_nvz, y0=0, x1=right_nvz, y1=court_width, fillcolor="rgba(255,165,0,0.1)", line=dict(color="#ff7f0e", width=0))

    # Service lines
    fig.add_shape(type="line", x0=left_nvz, y0=0, x1=left_nvz, y1=court_width, line=dict(color="#1f77b4", width=2))
    fig.add_shape(type="line", x0=right_nvz, y0=0, x1=right_nvz, y1=court_width, line=dict(color="#1f77b4", width=2))
    fig.add_shape(type="line", x0=0, y0=court_width / 2, x1=left_nvz, y1=court_width / 2, line=dict(color="#1f77b4", width=2, dash="dash"))
    fig.add_shape(type="line", x0=right_nvz, y0=court_width / 2, x1=court_length, y1=court_width / 2, line=dict(color="#1f77b4", width=2, dash="dash"))

    annotations = [
        dict(x=2, y=court_width - 1, text="Baseline", showarrow=False, font=dict(size=12)),
        dict(x=42, y=1, text="Baseline", showarrow=False, font=dict(size=12)),
        dict(x=court_length / 2, y=court_width + 1, text="Net", showarrow=False, font=dict(size=12)),
        dict(x=court_length / 2, y=court_width - nvz_depth - 0.5, text="Kitchen", showarrow=False, font=dict(size=12)),
    ]

    fig.update_layout(
        annotations=annotations,
        xaxis=dict(visible=False, range=[-1, court_length + 1]),
        yaxis=dict(visible=False, range=[-1, court_width + 1]),
        plot_bgcolor="white",
        margin=dict(l=10, r=10, t=10, b=10),
        height=500,
    )

    return fig


def build_rally_animation() -> go.Figure:
    # Simple rally path: serve -> return -> drop -> dink -> put-away
    path = [
        (2, 15),  # server contact
        (34, 5),  # deep serve
        (30, 15),  # return contact
        (14, 5),  # third-shot drop
        (22, 11),  # soft dink
        (20, 9),  # dink reply
        (24, 11),  # kitchen battle
        (18, 7),  # reset shot
        (26, 10),  # poach volley winner
    ]

    players_a = [(4, 6), (4, 14)]
    players_b = [(40, 6), (40, 14)]

    frames = []
    for step, (x, y) in enumerate(path):
        frames.append(
            go.Frame(
                data=[
                    go.Scatter(x=[pos[0] for pos in players_a], y=[pos[1] for pos in players_a], mode="markers", marker=dict(size=16, color="#1f77b4"), name="Team A"),
                    go.Scatter(x=[pos[0] for pos in players_b], y=[pos[1] for pos in players_b], mode="markers", marker=dict(size=16, color="#ff7f0e"), name="Team B"),
                    go.Scatter(x=[x], y=[y], mode="markers", marker=dict(size=18, color="#2ca02c"), name="Ball"),
                ],
                name=str(step),
                layout=go.Layout(title=dict(text=f"Point Progression • Shot {step + 1}")),
            )
        )

    fig = go.Figure(
        data=frames[0].data,
        frames=frames,
        layout=go.Layout(
            xaxis=dict(range=[0, 44], visible=False),
            yaxis=dict(range=[0, 20], visible=False),
            plot_bgcolor="white",
            margin=dict(l=10, r=10, t=40, b=10),
            height=500,
            updatemenus=[
                dict(
                    type="buttons",
                    showactive=False,
                    y=1,
                    x=1.05,
                    xanchor="right",
                    buttons=[
                        dict(label="Play", method="animate", args=[None, {"frame": {"duration": 600, "redraw": True}, "fromcurrent": True}]),
                        dict(label="Pause", method="animate", args=[[None], {"frame": {"duration": 0, "redraw": False}, "mode": "immediate", "transition": {"duration": 0}}]),
                    ],
                )
            ],
        ),
    )

    # Highlight the kitchen boundaries so animation overlays cleanly
    fig.add_shape(type="rect", x0=22 - 7, y0=0, x1=22 + 7, y1=20, line=dict(color="#ff7f0e", width=2, dash="dot"))

    return fig


court_tab, rules_tab, strategy_tab, animation_tab = st.tabs([
    "Court Layout",
    "Rules & Scoring",
    "Strategy Tips",
    "Sample Rally",
])

with court_tab:
    st.subheader("Court Dimensions")
    st.write(
        """
        The pickleball court mirrors badminton measurements: 44 feet long by 20 feet wide for doubles.
        Singles uses the same court size, so focus on spacing and positioning rather than boundary changes.
        """
    )
    st.plotly_chart(build_court_diagram(), use_container_width=True)

with rules_tab:
    st.subheader("Rules at a Glance")
    st.markdown(
        """
        **Serve Rotation**
        - Start on the right-hand service court; alternate sides when you win a point.
        - Serve underhand, contacting the ball below your navel.
        - Neither foot may touch the baseline or court until after the ball is struck.

        **Double Bounce Rule**
        - The serve must bounce before the returner contacts it.
        - The serving team must also allow the return to bounce before volleying.

        **Non-Volley Zone (Kitchen)**
        - You may enter the kitchen only after the ball bounces.
        - Volleying inside the kitchen or on its line is a fault.

        **Scoring**
        - Only the serving team scores points.
        - Games are typically played to 11 (win by 2). Tournaments may go to 15 or 21.
        - Call scores as: server score, receiver score, server number (1 or 2).
        """
    )

with strategy_tab:
    st.subheader("Beginner Strategy Checklist")
    st.markdown(
        """
        - **Deep Serve & Return**: Push opponents back to gain net control early.
        - **Third Shot Drop**: Arc the ball into the kitchen to neutralize hard hitters.
        - **Stay Compact**: Move with your partner laterally; keep a paddle's width between you.
        - **Target Feet**: For volleys, aim low to force pop-ups.
        - **Reset When Pressured**: Soften the ball into the kitchen to slow the pace.
        """
    )

    focus = st.selectbox("What do you want to practice next?", ["Serve Consistency", "Third Shot Drops", "Kitchen Dinks", "Transition Footwork"])

    recommendations = {
        "Serve Consistency": "Aim for waist-high contact with a smooth paddle arc. Practice alternating targets cross-court to sharpen placement.",
        "Third Shot Drops": "Use a slightly open paddle face and meet the ball in front of you. Focus on arc and landing inside the kitchen.",
        "Kitchen Dinks": "Keep your paddle out in front, using soft hands. Engage knees, not wrists, for control.",
        "Transition Footwork": "Split step as opponents strike the ball and shuffle forward together, covering the middle first.",
    }

    st.info(recommendations[focus])

with animation_tab:
    st.subheader("Animated Rally Walkthrough")
    st.write(
        """
        Press play to see a classic doubles point unfold: a deep serve, a steady third-shot drop, kitchen patience, and a finishing volley.
        Watch how players advance to the net together and respect the double-bounce rule.
        """
    )
    st.plotly_chart(build_rally_animation(), use_container_width=True)

st.divider()

st.markdown(
    """
    ### Practice Checklist

    - Warm up with cooperative dinks from the kitchen line.
    - Drill 20 third-shot drops alternating cross-court and middle.
    - Play mini games to 5 focusing on calling the score properly.
    - Track unforced errors; aim to keep rallies alive with patient shot selection.
    """
)

st.success("You're ready to take these fundamentals to the court. Grab a paddle and get practicing!")
