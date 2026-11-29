
import streamlit as st
import numpy as np
import plotly.graph_objects as go



st.set_page_config(
    page_title="CONIC QUEST",
    page_icon="🪐",
    layout="wide"
)


st.markdown("""
<style>
/* ===== CONIC QUEST: SPACE ARCADE THEME ===== */
:root {
    --cyan: #65f3ff;
    --pink: #ff75d8;
    --violet: #9c7bff;
    --ink: #f6f2ff;
}
.stApp {
    background:
      radial-gradient(ellipse at 15% 15%, rgba(86, 49, 160, .42), transparent 35%),
      radial-gradient(ellipse at 85% 25%, rgba(0, 177, 214, .20), transparent 32%),
      radial-gradient(ellipse at 50% 90%, rgba(173, 55, 175, .22), transparent 38%),
      linear-gradient(135deg, #090b20 0%, #111638 48%, #1b1035 100%);
    background-size: 180% 180%;
    animation: galaxyDrift 22s ease-in-out infinite alternate;
    color: var(--ink);
}
@keyframes galaxyDrift {
    0% { background-position: 0% 0%; }
    100% { background-position: 100% 100%; }
}
/* Star speckles */
.stApp:before {
    content: "";
    position: fixed;
    inset: 0;
    pointer-events: none;
    z-index: 0;
    opacity: .55;
    background-image:
      radial-gradient(2px 2px at 12% 22%, #fff 50%, transparent 60%),
      radial-gradient(1px 1px at 72% 18%, #9cf7ff 50%, transparent 60%),
      radial-gradient(2px 2px at 88% 67%, #fff 50%, transparent 60%),
      radial-gradient(1px 1px at 34% 78%, #ffb5f0 50%, transparent 60%),
      radial-gradient(1px 1px at 56% 44%, #fff 50%, transparent 60%);
    background-size: 310px 270px;
    animation: twinkle 5s ease-in-out infinite alternate;
}
@keyframes twinkle { from { opacity: .25; } to { opacity: .7; } }

.block-container { position: relative; z-index: 1; padding-top: 2rem; padding-bottom: 4rem; }
h1, h2, h3, h4 {
    color: #8df4ff !important;
    text-shadow: 0 0 18px rgba(75, 221, 255, .25);
}
p, li, label, .stMarkdown, .stCaption, [data-testid="stMetricLabel"],
[data-testid="stMetricValue"], [data-testid="stMetricDelta"] {
    color: #f5f2ff !important;
}
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #11152f 0%, #20143b 100%);
    border-right: 1px solid rgba(129, 111, 255, .35);
}
[data-testid="stSidebar"] * { color: #f5f2ff; }
[data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 { color: #82efff !important; }
.stButton > button {
    background: linear-gradient(100deg, #7657ff, #168fc7 60%, #e34bb8);
    color: #fff !important;
    border: 1px solid rgba(174, 235, 255, .45);
    border-radius: 14px;
    font-weight: 800;
    min-height: 46px;
    box-shadow: 0 5px 20px rgba(90, 73, 255, .25);
    transition: transform .18s ease, box-shadow .18s ease;
}
.stButton > button:hover {
    border: 1px solid #9ff8ff;
    transform: translateY(-2px);
    box-shadow: 0 8px 26px rgba(75, 221, 255, .35);
}
div[data-baseweb="select"] > div, .stNumberInput input,
.stTextInput input, .stTextArea textarea {
    background: #171d3c !important;
    color: #fff !important;
    border: 1px solid #6559a8 !important;
}
.stSlider [data-baseweb="slider"] { color: #76eaff; }
[data-testid="stExpander"] {
    background: rgba(33, 31, 72, .72);
    border: 1px solid rgba(132, 113, 255, .42);
    border-radius: 14px;
}
[data-testid="stAlert"] { border-radius: 14px; }
[data-testid="stMetric"] {
    background: rgba(34, 39, 83, .68);
    border: 1px solid rgba(119, 211, 255, .25);
    border-radius: 16px;
    padding: 14px;
}
hr { border-color: rgba(145, 133, 255, .35) !important; }

/* Cheer squad mascots. Hidden on narrow screens so they never cover controls. */
.quest-mascot {
    position: fixed;
    bottom: 18px;
    z-index: 999;
    font-size: 56px;
    line-height: 1;
    filter: drop-shadow(0 0 13px rgba(115, 226, 255, .55));
    animation: mascotBob 3s ease-in-out infinite;
    pointer-events: none;
}
.quest-mascot.left { left: 19.5rem; }
.quest-mascot.right { right: 18px; animation-delay: 1.1s; }
.quest-bubble {
    position: absolute;
    bottom: 62px;
    width: max-content;
    max-width: 170px;
    padding: 9px 12px;
    border-radius: 14px;
    background: #f6f2ff;
    color: #211644 !important;
    font: 800 12px/1.35 sans-serif;
    box-shadow: 0 5px 22px rgba(0,0,0,.3);
}
.quest-mascot.left .quest-bubble { left: 0; }
.quest-mascot.right .quest-bubble { right: 0; }
@keyframes mascotBob {
    0%, 100% { transform: translateY(0) rotate(-3deg); }
    50% { transform: translateY(-12px) rotate(3deg); }
}
@media (max-width: 900px) { .quest-mascot { display: none; } }
</style>
<div class="quest-mascot left"><span class="quest-bubble">YOU'VE GOT THIS, EXPLORER! 🚀</span>🧑‍🚀</div>
<div class="quest-mascot right"><span class="quest-bubble">LET'S CONQUER CONICS! 👾</span>👾</div>
""", unsafe_allow_html=True)




if "xp" not in st.session_state:
    st.session_state.xp = 0

if "best_scores" not in st.session_state:
    st.session_state.best_scores = {}

def award_xp(mission, score):
    """Only award the difference if the player improves."""
    old_score = st.session_state.best_scores.get(mission, 0)

    if score > old_score:
        st.session_state.xp += score - old_score
        st.session_state.best_scores[mission] = score
        return score - old_score

    return 0



def graph_layout(title, height=480):
    return dict(
        title=title,
        template="plotly_dark",
        xaxis_title="X",
        yaxis_title="Y",
        height=height,
        yaxis=dict(scaleanchor="x", scaleratio=1),
        margin=dict(l=30, r=30, t=60, b=30)
    )



st.sidebar.title("🪐 CONIC QUEST")
st.sidebar.caption("Learn • Explore • Play")

page = st.sidebar.radio(
    "MAIN MENU",
    [
        "🏠 Home",
        "🔵 Understanding Conics",
        "📏 Straight Lines & Conics",
        "✨ Reflective Property",
        "🌍 Real-Life Applications",
        "🎮 Challenge Arena"
    ]
)

st.sidebar.divider()

st.sidebar.metric("⭐ TOTAL XP", st.session_state.xp)

st.sidebar.progress(
    min(st.session_state.xp / 500, 1.0)
)

st.sidebar.caption("Complete missions to earn XP!")

st.sidebar.subheader("🏅 Your Best Scores")

if st.session_state.best_scores:
    for mission, score in st.session_state.best_scores.items():
        st.sidebar.write(f"{mission}: {score} XP")
else:
    st.sidebar.write("No missions completed yet!")



if page == "🏠 Home":

    st.markdown("""
    <div style="padding:28px 30px; margin:0 0 22px; border-radius:24px;
      background:linear-gradient(115deg,rgba(90,65,190,.72),rgba(16,150,190,.42),rgba(192,63,160,.45));
      border:1px solid rgba(145,231,255,.45); box-shadow:0 12px 40px rgba(0,0,0,.25);">
      <div style="font-size:13px; letter-spacing:4px; color:#c9faff; font-weight:900;">✦ SPACE ACADEMY • PLAYER ONE ✦</div>
      <div style="font-size:clamp(34px,5vw,58px); line-height:1.1; font-weight:1000; color:#ffffff; text-shadow:0 0 22px #55dfff; margin:10px 0;">🪐 CONIC QUEST</div>
      <div style="font-size:20px; color:#f6eaff; font-weight:800;">Your maths. Your mission. Your universe.</div>
      <div style="font-size:14px; color:#e7e4ff; margin-top:9px;">Explore • Experiment • Unlock • Become a Conic Champion</div>
    </div>
    """, unsafe_allow_html=True)

    st.title("🚀 Welcome, Explorer!")
    st.subheader("The ultimate mathematical adventure!")

    st.markdown("""
    Your adventure starts here! Explore the four conic sections through interactive
    experiments, real-life applications and mathematical missions.
    """)

    c1, c2, c3 = st.columns(3)

    c1.metric("🎮 Game Modes", "5")
    c2.metric("⭐ Your XP", st.session_state.xp)
    c3.metric("🏆 Missions", len(st.session_state.best_scores))

    st.divider()

    st.subheader("🚀 Your Mission")

    st.write("""
    1. Discover the four conic sections.
    2. Experiment with straight lines.
    3. Understand the reflective property of an ellipse.
    4. Explore applications in medicine and technology.
    5. Complete the interactive challenges!
    """)

    st.subheader("🌌 The Four Conic Sections")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 🔵 Circle")
        st.latex(r"x^2+y^2=r^2")

        st.markdown("### 🟠 Ellipse")
        st.latex(r"\frac{x^2}{a^2}+\frac{y^2}{b^2}=1")

    with col2:
        st.markdown("### 🟣 Parabola")
        st.latex(r"y^2=4ax")

        st.markdown("### 🔴 Hyperbola")
        st.latex(r"\frac{x^2}{a^2}-\frac{y^2}{b^2}=1")



elif page == "🔵 Understanding Conics":

    st.title("🔵 Understanding Conic Sections")

    conic = st.selectbox(
        "Choose a conic section:",
        ["Circle", "Ellipse", "Parabola", "Hyperbola"]
    )

    t = np.linspace(0, 2*np.pi, 500)

    fig = go.Figure()

    if conic == "Circle":

        r = st.slider("Radius", 1.0, 8.0, 4.0)

        fig.add_trace(go.Scatter(
            x=r*np.cos(t),
            y=r*np.sin(t),
            mode="lines",
            name="Circle"
        ))

        st.latex(r"x^2+y^2=r^2")
        st.write("Every point on a circle is the same distance from its centre.")

    elif conic == "Ellipse":

        a = st.slider("Semi-major axis (a)", 2.0, 8.0, 5.0)
        b = st.slider("Semi-minor axis (b)", 1.0, 7.0, 3.0)

        if b > a:
            st.warning("Keep b less than or equal to a for this graph.")
            b = a

        c = np.sqrt(a**2-b**2)

        fig.add_trace(go.Scatter(
            x=a*np.cos(t),
            y=b*np.sin(t),
            mode="lines",
            name="Ellipse"
        ))

        fig.add_trace(go.Scatter(
            x=[-c, c],
            y=[0, 0],
            mode="markers+text",
            text=["F1", "F2"],
            textposition="top center",
            name="Foci"
        ))

        st.latex(r"\frac{x^2}{a^2}+\frac{y^2}{b^2}=1")
        st.write(f"Focal distance c = {c:.2f}")

    elif conic == "Parabola":

        a = st.slider("Parameter a", 0.5, 5.0, 2.0)

        y = np.linspace(-7, 7, 400)
        x = y**2/(4*a)

        fig.add_trace(go.Scatter(
            x=x,
            y=y,
            mode="lines",
            name="Parabola"
        ))

        fig.add_trace(go.Scatter(
            x=[a],
            y=[0],
            mode="markers+text",
            text=["Focus"],
            name="Focus"
        ))

        st.latex(r"y^2=4ax")
        st.write(f"Focus: ({a}, 0)")

    else:

        a = st.slider("Horizontal semi-axis", 1.0, 5.0, 3.0)
        b = st.slider("Vertical semi-axis", 1.0, 5.0, 2.0)

        x = np.linspace(-8, 8, 500)

        inside = (x**2/a**2)-1
        y = b*np.sqrt(np.maximum(inside, 0))

        fig.add_trace(go.Scatter(
            x=x, y=y, mode="lines", name="Upper branch"
        ))

        fig.add_trace(go.Scatter(
            x=x, y=-y, mode="lines", name="Lower branch"
        ))

        st.latex(r"\frac{x^2}{a^2}-\frac{y^2}{b^2}=1")

    fig.update_layout(**graph_layout(f"Explore the {conic}"))

    st.plotly_chart(fig, use_container_width=True)



elif page == "📏 Straight Lines & Conics":

    st.title("📏 Straight Lines and Conics")

    st.write("Move the sliders to change the position of a straight line.")

    m = st.slider("Slope (m)", -3.0, 3.0, 1.0, 0.1)
    c = st.slider("Y-intercept (c)", -6.0, 6.0, 0.0, 0.5)

    x = np.linspace(-8, 8, 400)

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=3*np.cos(np.linspace(0, 2*np.pi, 400)),
        y=3*np.sin(np.linspace(0, 2*np.pi, 400)),
        mode="lines",
        name="Circle"
    ))

    fig.add_trace(go.Scatter(
        x=x,
        y=m*x+c,
        mode="lines",
        name="Straight line"
    ))

    fig.update_layout(**graph_layout("Line and Circle"))

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Three possible situations")

    col1, col2, col3 = st.columns(3)

    col1.markdown("### Secant")
    col1.write("Intersects the circle at two points.")

    col2.markdown("### Tangent")
    col2.write("Touches the circle at one point.")

    col3.markdown("### Non-intersecting")
    col3.write("Does not meet the circle.")

    st.subheader("Distance from a point to a line")

    st.latex(r"d=\frac{|Ax_1+By_1+C|}{\sqrt{A^2+B^2}}")


elif page == "✨ Reflective Property":

    st.title("✨ The Reflective Property of an Ellipse")

    st.write("""
    A ray originating at one focus of an ideal elliptical reflector
    reflects towards the other focus.
    """)

    a = 6
    b = 4
    c = np.sqrt(a**2-b**2)

    angle = st.slider("Move the reflection point", 10, 170, 60)

    theta = np.radians(angle)

    px = a*np.cos(theta)
    py = b*np.sin(theta)

    t = np.linspace(0, 2*np.pi, 500)

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=a*np.cos(t),
        y=b*np.sin(t),
        mode="lines",
        name="Ellipse"
    ))

    fig.add_trace(go.Scatter(
        x=[-c, c],
        y=[0, 0],
        mode="markers+text",
        text=["F1", "F2"],
        textposition="bottom center",
        name="Foci"
    ))

    fig.add_trace(go.Scatter(
        x=[-c, px],
        y=[0, py],
        mode="lines",
        name="Incoming ray"
    ))

    fig.add_trace(go.Scatter(
        x=[px, c],
        y=[py, 0],
        mode="lines",
        name="Reflected ray"
    ))

    fig.add_trace(go.Scatter(
        x=[px],
        y=[py],
        mode="markers+text",
        text=["P"],
        name="Reflection point"
    ))

    fig.update_layout(**graph_layout("Ellipse reflection"))

    st.plotly_chart(fig, use_container_width=True)

    st.latex(r"PF_1+PF_2=2a")

    st.info("""
    The normal at the reflection point bisects the angle between
    the two focal directions. This is the geometric basis of the
    ellipse's reflective property.
    """)


elif page == "🌍 Real-Life Applications":

    st.title("🌍 Conics in the Real World")

    application = st.selectbox(
        "Choose an application:",
        [
            "Kidney Stone Treatment",
            "Satellite Dishes",
            "Cassegrain Telescopes"
        ]
    )

    if application == "Kidney Stone Treatment":

        st.subheader("🏥 Ellipses in ESWL Treatment")

        st.write("""
        Some extracorporeal shock wave lithotripsy (ESWL) machines
        use an ellipsoidal reflector to concentrate acoustic
        shock-wave energy near a kidney stone.
        """)

        st.write("""
        1. The reflector has an elliptical shape.
        2. Shock waves originate near one focus.
        3. The reflector directs energy towards the other focus.
        4. The kidney stone is positioned near that second focus.
        """)

        st.latex(r"PF_1+PF_2=2a")

        st.warning("""
        This is a mathematical explanation, not a medical treatment
        simulator. Real treatment uses specialised equipment and imaging.
        """)

    elif application == "Satellite Dishes":

        st.subheader("📡 Parabolic Satellite Dishes")

        st.write("""
        A parabolic dish reflects approximately parallel incoming
        signals towards its focus, where a receiver is placed.
        """)

        a = st.slider("Parabola parameter", 1.0, 4.0, 2.0)

        y = np.linspace(-5, 5, 300)
        x = y**2/(4*a)

        fig = go.Figure()

        fig.add_trace(go.Scatter(
            x=x, y=y,
            mode="lines",
            name="Parabolic dish"
        ))

        fig.add_trace(go.Scatter(
            x=[a], y=[0],
            mode="markers+text",
            text=["Focus"],
            name="Receiver"
        ))

        fig.update_layout(**graph_layout("Parabolic Dish"))

        st.plotly_chart(fig, use_container_width=True)

        st.latex(r"y^2=4ax")

    else:

        st.subheader("🔭 Cassegrain Telescopes")

        st.write("""
        A common Cassegrain telescope uses a parabolic primary mirror
        and a hyperbolic secondary mirror.

        The secondary mirror redirects light through an opening
        in the primary mirror towards the detector or eyepiece.
        """)

        st.latex(r"\frac{x^2}{a^2}-\frac{y^2}{b^2}=1")

        st.info("The exact mirror design varies between telescope models.")




elif page == "🎮 Challenge Arena":

    st.title("🎮 CHALLENGE ARENA")
    st.markdown("### ⚡ Choose your mission. Beat your best score. Level up!")
    st.write("Complete missions, improve your accuracy and earn XP!")

    game = st.selectbox(
        "Choose your mission:",
        [
            "🎯 Focus Finder",
            "📡 Signal Rescue",
            "📏 Tangent Master",
            "🌀 Hyperbola Explorer",
            "🚀 Coordinate Mission"
        ]
    )

 

    if game == "🎯 Focus Finder":

        st.header("🎯 FOCUS FINDER")
        st.subheader("Mission: Hit the target using ellipse geometry!")

        st.write("""
        An elliptical reflector has the equation:
        """)

        st.latex(r"\frac{x^2}{25}+\frac{y^2}{9}=1")

        st.write("""
        Find the coordinates of both foci. Then position the
        laser source and adjust its direction to send the
        reflected ray towards the target.
        """)

        a = 5.0
        b = 3.0
        c = 4.0

        st.markdown("### STEP 1: Find the two foci")

        col1, col2 = st.columns(2)

        with col1:
            guess_x1 = st.number_input("First focus X", value=0.0, step=0.5)
            guess_y1 = st.number_input("First focus Y", value=0.0, step=0.5)

        with col2:
            guess_x2 = st.number_input("Second focus X", value=0.0, step=0.5)
            guess_y2 = st.number_input("Second focus Y", value=0.0, step=0.5)

        st.markdown("### STEP 2: Position the laser source")

        sx = st.slider("Laser source X", -4.5, 4.5, -3.0, 0.1)
        sy = st.slider("Laser source Y", -2.5, 2.5, 0.0, 0.1)

        angle = st.slider("Laser direction (degrees)", 0, 359, 35)

        st.caption("The laser source should be positioned near the first focus.")

     
        radians = np.radians(angle)
        dx = np.cos(radians)
        dy = np.sin(radians)

      

        A = dx**2/a**2 + dy**2/b**2
        B = 2*(sx*dx/a**2 + sy*dy/b**2)
        C = sx**2/a**2 + sy**2/b**2 - 1

        discriminant = B**2 - 4*A*C

        fig = go.Figure()

        t_values = np.linspace(0, 2*np.pi, 500)

        fig.add_trace(go.Scatter(
            x=a*np.cos(t_values),
            y=b*np.sin(t_values),
            mode="lines",
            name="Elliptical reflector"
        ))

      
        fig.add_trace(go.Scatter(
            x=[-c, c],
            y=[0, 0],
            mode="markers+text",
            text=["F1", "TARGET F2"],
            textposition="bottom center",
            marker=dict(size=12),
            name="Actual foci"
        ))

      
        fig.add_trace(go.Scatter(
            x=[guess_x1, guess_x2],
            y=[guess_y1, guess_y2],
            mode="markers",
            marker=dict(size=10, symbol="x"),
            name="Your guesses"
        ))

        # Source
        fig.add_trace(go.Scatter(
            x=[sx],
            y=[sy],
            mode="markers+text",
            text=["LASER"],
            textposition="top center",
            marker=dict(size=12),
            name="Laser source"
        ))

        miss_distance = 999.0

        if discriminant >= 0:

            root1 = (-B - np.sqrt(discriminant))/(2*A)
            root2 = (-B + np.sqrt(discriminant))/(2*A)

            positive_roots = [r for r in [root1, root2] if r > 0]

            if positive_roots:

                ray_t = min(positive_roots)

                ix = sx + ray_t*dx
                iy = sy + ray_t*dy

              
                nx = ix/a**2
                ny = iy/b**2

                normal_length = np.sqrt(nx**2 + ny**2)
                nx /= normal_length
                ny /= normal_length

                
                dot = dx*nx + dy*ny

                rx = dx - 2*dot*nx
                ry = dy - 2*dot*ny

               
                target_x = c
                target_y = 0

                vx = target_x - ix
                vy = target_y - iy

                projection = vx*rx + vy*ry

                if projection >= 0:
                    miss_distance = np.sqrt(
                        (vx-projection*rx)**2 +
                        (vy-projection*ry)**2
                    )
                else:
                    miss_distance = np.sqrt(vx**2 + vy**2)

             
                fig.add_trace(go.Scatter(
                    x=[sx, ix],
                    y=[sy, iy],
                    mode="lines",
                    line=dict(width=4, dash="dash"),
                    name="Incoming ray"
                ))

             
                fig.add_trace(go.Scatter(
                    x=[ix, ix+rx*12],
                    y=[iy, iy+ry*12],
                    mode="lines",
                    line=dict(width=4),
                    name="Reflected ray"
                ))

                fig.add_trace(go.Scatter(
                    x=[ix],
                    y=[iy],
                    mode="markers",
                    marker=dict(size=10),
                    name="Reflection point"
                ))

        fig.update_layout(**graph_layout("FOCUS FINDER SIMULATOR", 550))

        st.plotly_chart(fig, use_container_width=True)

        st.markdown("### STEP 3: Check your mission")

        if st.button("🚀 CHECK MY ACCURACY"):

            focus_error = (
                abs(guess_x1 + 4) +
                abs(guess_y1) +
                abs(guess_x2 - 4) +
                abs(guess_y2)
            )

            focus_score = max(0, 50 - int(focus_error*8))

            if miss_distance < 999:
                ray_score = max(0, 50 - int(miss_distance*20))
            else:
                ray_score = 0

            total_score = focus_score + ray_score

            earned = award_xp("Focus Finder", total_score)

            st.subheader(f"🏆 Your score: {total_score}/100")
            st.write(f"Focus accuracy: {focus_score}/50")
            st.write(f"Ray accuracy: {ray_score}/50")
            st.write(f"Distance from target: {miss_distance:.3f}")

            if earned > 0:
                st.success(f"You earned {earned} new XP!")
            else:
                st.info("You did not beat your previous best score.")

            if total_score >= 90:
                st.balloons()
                st.success("💎 PERFECT FOCUS MASTER!")

            elif total_score >= 60:
                st.success("🥈 Great work, Explorer!")

            else:
                st.warning("Keep experimenting and try again!")

            with st.expander("See the mathematical solution"):
                st.write("For the ellipse:")
                st.latex(r"c^2=a^2-b^2")
                st.latex(r"c^2=25-9=16")
                st.latex(r"c=4")
                st.write("Therefore, the foci are (-4, 0) and (4, 0).")

    elif game == "📡 Signal Rescue":

        st.header("📡 SIGNAL RESCUE")

        st.write("""
        A satellite dish follows the equation:
        """)

        st.latex(r"y^2=4ax")

        st.write("""
        Find the focus and position the receiver there to collect
        the incoming signals.
        """)

        a = 3.0

        receiver = st.slider("Move receiver along X-axis", 0.0, 6.0, 1.0, 0.1)

        y = np.linspace(-6, 6, 300)
        x = y**2/(4*a)

        fig = go.Figure()

        fig.add_trace(go.Scatter(
            x=x, y=y,
            mode="lines",
            name="Parabolic dish"
        ))

        fig.add_trace(go.Scatter(
            x=[receiver], y=[0],
            mode="markers+text",
            text=["Receiver"],
            textposition="top center",
            marker=dict(size=14),
            name="Receiver"
        ))

        fig.update_layout(**graph_layout("SIGNAL RESCUE"))

        st.plotly_chart(fig, use_container_width=True)

        if st.button("📡 CHECK RECEIVER POSITION"):

            error = abs(receiver-a)
            score = max(0, 100-int(error*30))

            earned = award_xp("Signal Rescue", score)

            st.subheader(f"Your score: {score}/100")

            if earned:
                st.success(f"You earned {earned} XP!")

            if error < 0.15:
                st.balloons()
                st.success("📡 SIGNAL SUCCESSFULLY CAPTURED!")

            else:
                st.warning("The receiver is not at the focus yet.")

            st.write(f"The correct focus is ({a}, 0).")

    elif game == "📏 Tangent Master":

        st.header("📏 TANGENT MASTER")

        st.write("""
        Your mission is to make a straight line tangent to a circle
        of radius 3 centred at the origin.
        """)

        st.latex(r"x^2+y^2=9")
        st.latex(r"y=mx+c")

        m = st.slider("Adjust slope (m)", -3.0, 3.0, 1.0, 0.1)
        intercept = st.slider("Adjust intercept (c)", -6.0, 6.0, 0.0, 0.1)

        x = np.linspace(-7, 7, 400)

        fig = go.Figure()

        t = np.linspace(0, 2*np.pi, 400)

        fig.add_trace(go.Scatter(
            x=3*np.cos(t),
            y=3*np.sin(t),
            mode="lines",
            name="Circle"
        ))

        fig.add_trace(go.Scatter(
            x=x,
            y=m*x+intercept,
            mode="lines",
            name="Your line"
        ))

        fig.update_layout(**graph_layout("TANGENT MASTER"))

        st.plotly_chart(fig, use_container_width=True)

        if st.button("🎯 CHECK MY LINE"):

            distance = abs(intercept)/np.sqrt(m**2+1)
            error = abs(distance-3)

            score = max(0, 100-int(error*35))

            earned = award_xp("Tangent Master", score)

            st.subheader(f"Your score: {score}/100")

            st.write(f"Distance from centre to line: {distance:.3f}")

            if earned:
                st.success(f"You earned {earned} XP!")

            if error < 0.1:
                st.balloons()
                st.success("🎯 PERFECT! YOUR LINE IS TANGENT!")

            else:
                st.warning("Adjust the slope or intercept and try again.")

    elif game == "🌀 Hyperbola Explorer":

        st.header("🌀 HYPERBOLA EXPLORER")

        st.write("Identify the values of a and b from the equation.")

        st.latex(r"\frac{x^2}{16}-\frac{y^2}{9}=1")

        guess_a = st.number_input("Your value of a", 1.0, 10.0, 1.0, 0.5)
        guess_b = st.number_input("Your value of b", 1.0, 10.0, 1.0, 0.5)

        if st.button("🌀 CHECK ANSWER"):

            error = abs(guess_a-4)+abs(guess_b-3)

            score = max(0, 100-int(error*30))

            earned = award_xp("Hyperbola Explorer", score)

            st.subheader(f"Your score: {score}/100")

            if earned:
                st.success(f"You earned {earned} XP!")

            if error == 0:
                st.balloons()
                st.success("🏆 PERFECT! YOU FOUND BOTH PARAMETERS!")

            else:
                st.warning("Look carefully at the denominators.")

            with st.expander("Show solution"):
                st.latex(r"a=\sqrt{16}=4")
                st.latex(r"b=\sqrt{9}=3")


    elif game == "🚀 Coordinate Mission":

        st.header("🚀 COORDINATE MISSION")

        st.write("""
        Your mission is to create the straight line:
        """)

        st.latex(r"y=2x-1")

        st.write("Adjust the sliders until your graph matches the equation.")

        m = st.slider("Choose slope", -4.0, 4.0, 0.0, 0.1)
        c = st.slider("Choose Y-intercept", -5.0, 5.0, 0.0, 0.1)

        x = np.linspace(-6, 6, 300)

        fig = go.Figure()

        fig.add_trace(go.Scatter(
            x=x,
            y=2*x-1,
            mode="lines",
            name="Target line",
            line=dict(dash="dash")
        ))

        fig.add_trace(go.Scatter(
            x=x,
            y=m*x+c,
            mode="lines",
            name="Your line"
        ))

        fig.update_layout(**graph_layout("COORDINATE MISSION"))

        st.plotly_chart(fig, use_container_width=True)

        if st.button("🚀 SUBMIT MY LINE"):

            error = abs(m-2)+abs(c+1)

            score = max(0, 100-int(error*25))

            earned = award_xp("Coordinate Mission", score)

            st.subheader(f"Your score: {score}/100")

            if earned:
                st.success(f"You earned {earned} XP!")

            if error < 0.1:
                st.balloons()
                st.success("🚀 MISSION COMPLETED!")

            else:
                st.warning("Your line does not match the target yet.")


st.sidebar.divider()
st.sidebar.caption("CONIC QUEST")
st.sidebar.caption("Explore the mathematics of our world! 🪐")


