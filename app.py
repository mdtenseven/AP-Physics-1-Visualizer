import streamlit as st
import numpy as np
import pandas as pd

# Page Layout Setup
st.set_page_config(page_title="AP Physics 1 & C Study Suite", page_icon="🍎", layout="wide")
st.title("🍎 AP Physics 1 & C: Mechanics Interactive Suite")
st.write("Choose your course in the sidebar to explore interactive solvers, graphs, and derivations.")

g = 9.8

# --- SIDEBAR: DYNAMIC TWO-TIER NAVIGATION ---
st.sidebar.header("📚 Course Curriculum Navigator")

# 0. Select the Course
course = st.sidebar.selectbox(
    "Choose Your Course",
    ["AP Physics 1", "AP Physics C: Mechanics"]
)

# 1. Select the Unit (changes based on course)
if course == "AP Physics 1":
    unit_choice = st.sidebar.selectbox(
        "Select AP Physics 1 Unit",
        [
            "Unit 1: Kinematics",
            "Unit 2: Dynamics",
            "Unit 3: Circular Motion & Gravitation",
            "Unit 4: Energy",
            "Unit 5: Momentum",
            "Unit 6: Simple Harmonic Motion",
            "Unit 7: Torque & Rotational Motion",
            "Unit 8: Properties of Fluids"
        ]
    )
else:
    unit_choice = st.sidebar.selectbox(
        "Select AP Physics C Unit",
        [
            "AP Physics C - Unit 1: Kinematics (Calculus)",
            "AP Physics C - Unit 2: Force & Translational Dynamics",
            "AP Physics C - Unit 3: Work, Energy, & Power",
            "AP Physics C - Unit 4: Linear Momentum"
        ]
    )

# 2. Dynamically update topics based on chosen unit
if unit_choice == "Unit 1: Kinematics":
    topic = st.sidebar.selectbox("Select Topic Challenge", ["1D Motion: Freefall & Acceleration"]) # <-- keep your exact AP Physics 1 lists here!
elif unit_choice == "Unit 2: Dynamics":
    topic = st.sidebar.selectbox("Select Topic Challenge", ["Newton's Second Law ($F=ma$)"])
elif unit_choice == "Unit 3: Circular Motion & Gravitation":
    topic = st.sidebar.selectbox("Select Topic Challenge", ["Centripetal Acceleration & Force"])
elif unit_choice == "Unit 4: Energy":
    topic = st.sidebar.selectbox("Select Topic Challenge", ["Conservation of Mechanical Energy"])
elif unit_choice == "Unit 5: Momentum":
    topic = st.sidebar.selectbox("Select Topic Challenge", ["Impulse & Force-Time Graphs"])
elif unit_choice == "Unit 6: Simple Harmonic Motion":
    topic = st.sidebar.selectbox("Select Topic Challenge", ["Mass-Spring Oscillators"])
elif unit_choice == "Unit 7: Torque & Rotational Motion":
    topic = st.sidebar.selectbox("Select Topic Challenge", ["Torque & Rotational Equilibrium"])
elif unit_choice == "Unit 8: Properties of Fluids":
    topic = st.sidebar.selectbox("Select Topic Challenge", ["Hydrostatic Pressure", "Buoyancy"])
elif unit_choice == "AP Physics C - Unit 1: Kinematics (Calculus)":
    topic = st.sidebar.selectbox("Select Topic Challenge", ["Derivatives & Integrals of Motion"])
elif unit_choice == "AP Physics C - Unit 2: Force & Translational Dynamics":
    topic = st.sidebar.selectbox("Select Topic Challenge", ["Air Resistance & Terminal Velocity"])
elif unit_choice == "AP Physics C - Unit 3: Work, Energy, & Power":
    topic = st.sidebar.selectbox("Select Topic Challenge", ["Work Done by a Variable Force"])
elif unit_choice == "AP Physics C - Unit 4: Linear Momentum":
    topic = st.sidebar.selectbox("Select Topic Challenge", ["Variable Force Impulse (Integration)"])

# ==========================================================
# UNIT 1: KINEMATICS
# ==========================================================
if topic == "1D Motion: Freefall & Acceleration":
    st.subheader("📐 1D Motion & Freefall Calculator")
    h = st.slider("Drop Height ($y_0$) in meters", 1.0, 200.0, 50.0)
    
    t_drop = np.sqrt((2 * h) / g)
    v_final = g * t_drop
    
    st.markdown("#### 📊 Calculated Kinematics Values")
    m1, m2 = st.columns(2)
    m1.metric("Time to Hit Ground", f"{t_drop:.2f} s")
    m2.metric("Impact Velocity ($v_f$)", f"{v_final:.2f} m/s")
    
    t_arr = np.linspace(0, t_drop, 100)
    y_arr = h - (0.5 * g * t_arr**2)
    st.line_chart(pd.DataFrame({"Position (m)": y_arr}, index=t_arr))

    st.success("📝 **How to Solve it Properly:**")
    st.write("1. **Identify Knowns:** Initial velocity $v_0 = 0$, acceleration $a = -g = -9.8\\text{ m/s}^2$, and vertical displacement $\\Delta y = -h$.")
    st.write("2. **Isolate Time:** Use the kinematic equation $\\Delta y = v_0t + \\frac{1}{2}at^2 \\rightarrow -h = -\\frac{1}{2}gt^2$. Rearranging yields $t = \\sqrt{\\frac{2h}{g}}$.")

elif topic == "2D Motion: Projectile Trajectories":
    st.subheader("🚀 2D Projectile Trajectory Calculator")
    v0 = st.slider("Initial Launch Velocity ($v_0$) in m/s", 5.0, 50.0, 25.0)
    angle = st.slider("Launch Angle ($\\theta$) in degrees", 10, 80, 45)
    rad = np.radians(angle)
    
    t_flight = (2 * v0 * np.sin(rad)) / g
    max_range = (v0**2 * np.sin(2 * rad)) / g
    
    st.markdown("#### 📊 Calculated Flight Profiles")
    m1, m2 = st.columns(2)
    m1.metric("Total Flight Duration", f"{t_flight:.2f} s")
    m2.metric("Max Horizontal Distance", f"{max_range:.2f} m")
    
    t_p = np.linspace(0, t_flight, 100)
    x_p = v0 * np.cos(rad) * t_p
    y_p = (v0 * np.sin(rad) * t_p) - (0.5 * g * t_p**2)
    st.line_chart(pd.DataFrame({"Vertical Height (m)": y_p}, index=x_p))

    st.success("📝 **How to Solve it Properly:**")
    st.write("1. Split vectors: $v_x = v_0\\cos\\theta$, $v_y = v_0\\sin\\theta$.")
    st.write("2. Set vertical position to 0 to find flight duration: $t = \\frac{2v_0\\sin\\theta}{g}$. Then find range: $x = v_x \\cdot t$.")

# ==========================================================
# UNIT 2: DYNAMICS
# ==========================================================
elif topic == "Newton's Second Law ($F=ma$)":
    st.subheader("🧱 Standard Force Acceleration Solver")
    m = st.slider("Object Mass ($m$) in kg", 1.0, 50.0, 10.0)
    f = st.slider("Net External Force ($F$) in Newtons", 0.0, 200.0, 50.0)
    a = f / m
    st.metric("System Acceleration ($a$)", f"{a:.2f} m/s²")
    
    st.success("📝 **How to Solve it Properly:**")
    st.write("1. Draw a Free Body Diagram (FBD) and net up all pointing force vectors along your working plane axis.")
    st.write("2. Apply Newton's Second Law: $\\Sigma F = ma$. Isolate acceleration: $a = \\frac{\\Sigma F}{m}$.")

elif topic == "Inclined Planes with Friction":
    st.subheader("📐 Inclined Plane Force Solver")
    m = st.slider("Mass ($m$) in kg", 1.0, 50.0, 10.0)
    theta = st.slider("Ramp Angle ($\\theta$)", 0, 90, 30)
    mu = st.slider("Friction Coefficient ($\\mu_k$)", 0.0, 0.9, 0.2)
    
    rad = np.radians(theta)
    f_parallel = m * g * np.sin(rad)
    f_normal = m * g * np.cos(rad)
    f_friction = mu * f_normal
    net_f = f_parallel - f_friction
    a = net_f / m if net_f > 0 else 0.0
    
    st.metric("Net Down-Ramp Acceleration ($a$)", f"{a:.2f} m/s²")
    st.success("📝 **How to Solve it Properly:**")
    st.write("1. Tilt your coordinate axis to line up parallel with the ramp slope face.")
    st.write("2. Split gravity down: Force pulling down slope is $mg\\sin\\theta$. Normal force holding object is $mg\\cos\\theta$.")

elif topic == "Atwood Systems (Connected Masses)":
    st.subheader("🛞 Atwood Machine System Solver")
    m1 = st.slider("Mass 1 ($m_1$) in kg", 1.0, 50.0, 10.0)
    m2 = st.slider("Mass 2 ($m_2$) in kg", 1.0, 50.0, 15.0)
    
    a = (abs(m2 - m1) * g) / (m1 + m2)
    st.metric("System Net Acceleration ($a$)", f"{a:.2f} m/s²")
    st.success("📝 **How to Solve it Properly:**")
    st.write("1. Treat both coupled weights as a single system box moving along a unified string line.")
    st.write("2. Total moving mass is $(m_1 + m_2)$. Net external force is the difference in weights: $|m_2 - m_1|g$.")

# ==========================================================
# UNIT 3: CIRCULAR MOTION & GRAVITATION
# ==========================================================
elif topic == "Centripetal Acceleration & Forces":
    st.subheader("🔄 Centripetal Motion Solver")
    m = st.slider("Mass ($m$) in kg", 0.5, 20.0, 5.0)
    r = st.slider("Radius ($r$) in meters", 1.0, 50.0, 10.0)
    v = st.slider("Tangential Velocity ($v$) in m/s", 1.0, 30.0, 12.0)
    
    a_c = (v**2) / r
    f_c = m * a_c
    
    st.metric("Centripetal Acceleration ($a_c$)", f"{a_c:.2f} m/s²")
    st.metric("Required Centripetal Force ($F_c$)", f"{f_c:.1f} N")
    st.success("📝 **How to Solve it Properly:**")
    st.write("1. Centripetal force is a placeholder concept, not a new force type. Identify what physical interaction provides it (e.g. friction, tension, gravity).")

elif topic == "Newton's Law of Universal Gravitation":
    st.subheader("🌌 Gravitational Force Calculator")
    m1 = st.slider("Mass of Body 1 ($m_1$) in kg", 1e22, 1e25, 6e24)
    r = st.slider("Separation Distance ($r$) in meters", 1e6, 1e8, 6.37e6)
    
    G = 6.674e-11
    force_g = (G * m1) / (r**2)
    st.metric("Gravitational Acceleration Field Strength ($g$)", f"{force_g:.2f} N/kg (m/s²)")
    st.success("📝 **How to Solve it Properly:**")
    st.write("1. Apply Newton's Inverse Square Law: $F_G = G \\frac{m_1 m_2}{r^2}$. Doubling the distance drops the tracking pull to a quarter of its value.")

# ==========================================================
# UNIT 4: ENERGY
# ==========================================================
elif topic == "Conservation of Mechanical Energy":
    st.subheader("🎢 Roller Coaster Mechanical Energy Solver")
    h = st.slider("Initial Apex Height ($h$) in meters", 1.0, 100.0, 30.0)
    
    v_bottom = np.sqrt(2 * g * h)
    st.metric("Velocity at Bottom ($v_{max}$)", f"{v_bottom:.2f} m/s")
    st.success("📝 **How to Solve it Properly:**")
    st.write("1. If no non-conservative work occurs (like friction), total mechanical energy stays constant: $E_i = E_f$.")
    st.write("2. $mgh = \\frac{1}{2}mv^2$. Mass cancels out entirely, yielding the conservation velocity model: $v = \\sqrt{2gh}$.")

elif topic == "Work-Energy Theorem & Power":
    st.subheader("⚡ Work, Kinetic Energy, and Power Solver")
    f = st.slider("Applied Constant Force ($F$) in Newtons", 0.0, 100.0, 20.0)
    d = st.slider("Distance Moved ($d$) in meters", 1.0, 50.0, 10.0)
    
    work = f * d
    st.metric("Total Work Done on System ($\Delta K$)", f"{work:.1f} Joules")
    st.success("📝 **How to Solve it Properly:**")
    st.write("1. Work represents change in structural system energy: $W = \\Delta E = Fd\\cos\\theta$.")

# ==========================================================
# UNIT 5: MOMENTUM
# ==========================================================
elif topic == "Impulse & Force-Time Graphs":
    st.subheader("🔨 Impulse Impact Collision Tracker")
    f = st.slider("Average Impact Force ($F_{avg}$) in Newtons", 10.0, 1000.0, 200.0)
    t = st.slider("Collision Contact Time ($\\Delta t$) in seconds", 0.001, 0.100, 0.020, step=0.001)
    
    impulse = f * t
    st.metric("Total Impulse Delivered ($\\Delta p$)", f"{impulse:.3f} N·s (kg·m/s)")
    st.success("📝 **How to Solve it Properly:**")
    st.write("1. Impulse equals the change in momentum: $J = \\Delta p = F_{avg}\\Delta t$. On a force-time graph, look for the area under the curve.")

elif topic == "Collisions: Elastic vs. Inelastic":
    st.subheader("💥 Completely Inelastic Crash Calculator")
    m1 = st.slider("Car 1 Mass ($m_1$) in kg", 500, 3000, 1200)
    v1 = st.slider("Car 1 Initial Velocity ($v_1$) in m/s", 1, 40, 20)
    m2 = st.slider("Car 2 Mass ($m_2$) in kg (Stationary)", 500, 3000, 1500)
    
    vf = (m1 * v1) / (m1 + m2)
    st.metric("Post-Collision Stuck Velocity ($v_f$)", f"{vf:.2f} m/s")
    st.success("📝 **How to Solve it Properly:**")
    st.write("1. Momentum is conserved in all isolated collisions: $p_i = p_f$.")
    st.write("2. Setup equation: $m_1v_1 + m_2v_2 = (m_1 + m_2)v_f$. Isolate final combined speed.")

# ==========================================================
# UNIT 6: SIMPLE HARMONIC MOTION
# ==========================================================
elif topic == "Mass-Spring Oscillators":
    st.subheader("🪱 Mass-Spring System Oscillator Solver")
    m = st.slider("Hanging Mass ($m$) in kg", 0.1, 10.0, 2.0)
    k = st.slider("Spring Constant ($k$) in N/m", 10, 500, 100)
    
    period = 2 * np.pi * np.sqrt(m / k)
    st.metric("Period of Oscillation ($T$)", f"{period:.2f} seconds")
    st.success("📝 **How to Solve it Properly:**")
    st.write("1. Period depends strictly on inertial mass and systemic spring elasticity stiffness: $T_s = 2\\pi\\sqrt{\\frac{m}{k}}$. Amplitude has zero effect on period time!")

elif topic == "Simple Pendulum Periodicity":
    st.subheader("⏳ Simple Gravity Pendulum Calculator")
    L = st.slider("String Length ($L$) in meters", 0.1, 10.0, 2.0)
    
    period = 2 * np.pi * np.sqrt(L / g)
    st.metric("Period of Swing ($T$)", f"{period:.2f} seconds")
    st.success("📝 **How to Solve it Properly:**")
    st.write("1. Apply pendulum equation: $T_p = 2\\pi\\sqrt{\\frac{L}{g}}$. Changing hanging bob mass will not alter the clock swing tempo!")

# ==========================================================
# UNIT 7: TORQUE & ROTATIONAL MOTION
# ==========================================================
elif topic == "Torque & Rotational Equilibrium":
    st.subheader("🔧 Torque Lever Arm Force Engine")
    f = st.slider("Applied Perpendicular Force ($F$) in Newtons", 1.0, 100.0, 30.0)
    r = st.slider("Lever Arm Distance ($r$) from pivot in meters", 0.1, 5.0, 1.5)
    
    torque = f * r
    st.metric("Net Torque Generated ($\\tau$)", f"{torque:.1f} N·m")
    st.success("📝 **How to Solve it Properly:**")
    st.write("1. Torque is the rotational counterpart of force: $\\tau = rF\\sin\\theta$. Use maximum force vectors perpendicular to the lever axis.")

elif topic == "Rotational Inertia & Angular Momentum":
    st.subheader("🌀 Angular Momentum Conservation Solver")
    inertia = st.slider("Rotational Inertia ($I$) in kg·m²", 0.5, 20.0, 4.0)
    omega = st.slider("Angular Velocity ($\\omega$) in rad/s", 1.0, 20.0, 5.0)
    
    L_momentum = inertia * omega
    st.metric("Total System Angular Momentum ($L$)", f"{L_momentum:.1f} kg·m²/s")
    st.success("📝 **How to Solve it Properly:**")
    st.write("1. Angular momentum stays conserved if zero net external torque acts on the system: $L = I\\omega$. If an ice skater pulls their arms in (reducing $I$), rotational speed ($\\omega$) must spike upward!")

# ==========================================================
# UNIT 8: PROPERTIES OF FLUIDS
# ==========================================================
elif topic == "Hydrostatic Pressure":
    st.subheader("🌊 Hydrostatic Pressure Calculator")
    st.write("Calculate how pressure increases as an object descends deeper into a fluid column.")
    
    depth = st.slider("Depth ($h$) in meters below surface", 0.0, 100.0, 10.0)
    fluid_density = st.selectbox("Select Fluid Medium", ["Fresh Water (1000 kg/m³)", "Salt Water (1025 kg/m³)", "Mercury (13600 kg/m³)"])
    
    rho = 1000 if "Fresh" in fluid_density else (1025 if "Salt" in fluid_density else 13600)
    P_atm = 101325
    
    P_gauge = rho * g * depth
    P_total = P_atm + P_gauge
    
    st.markdown("#### 📊 Calculated Pressure Outputs")
    p1, p2 = st.columns(2)
    p1.metric("Gauge Pressure ($\\rho gh$)", f"{P_gauge/1000:.1f} kPa")
    p2.metric("Total Absolute Pressure ($P_{atm} + \\rho gh$)", f"{P_total/1000:.1f} kPa")
    
    d_range = np.linspace(0, 100, 100)
    p_curve = (P_atm + (rho * g * d_range)) / 1000
    pressure_df = pd.DataFrame({'Depth (m)': d_range, 'Total Pressure (kPa)': p_curve}).set_index('Depth (m)')
    st.line_chart(pressure_df)
    
    st.success("📝 **How to Solve it Properly:**")
    st.write("1. **Gauge vs. Absolute:** Gauge pressure is *only* the pressure created by the fluid weight itself ($\\rho gh$). Absolute pressure adds ambient atmospheric air pressure ($1.01 \\times 10^5\\text{ Pa}$).")

elif topic == "Buoyancy & Archimedes' Principle":
    st.subheader("⚓ Archimedes' Principle & Buoyant Force Solver")
    st.write("Explore whether an object floats or sinks by calculating the buoyant support upward push vector.")
    
    obj_vol = st.slider("Total Object Volume ($V$) in cubic meters", 0.01, 5.0, 0.50, step=0.01)
    submerged_pct = st.slider("Percentage Submerged (%)", 1, 100, 100)
    
    rho_water = 1000
    V_displaced = obj_vol * (submerged_pct / 100)
    f_buoyant = rho_water * g * V_displaced
    
    st.markdown("#### 📊 Calculated Buoyant Metrics")
    b1, b2 = st.columns(2)
    b1.metric("Displaced Fluid Volume ($V_{disp}$)", f"{V_displaced:.3f} m³")
    b2.metric("Upward Buoyant Force ($F_B = \\rho V g$)", f"{f_buoyant:.1f} Newtons")
    
    st.success("📝 **How to Solve it Properly:**")
    st.write("1. **Archimedes' Golden Law:** Buoyant force equals the weight of the fluid pushed out of the way: $F_B = \\rho_{fluid}V_{submerged}g$.")
# ==========================================================
# AP PHYSICS C: MECHANICS (UNITS 1–4)
# ==========================================================
elif topic == "Derivatives & Integrals of Motion":
    st.subheader("📈 AP Physics C Unit 1: Calculus Kinematics")
    st.write("Model position $x(t) = A t^3 + B t^2 + C t$, then find velocity $v(t) = \\frac{dx}{dt}$ and acceleration $a(t) = \\frac{dv}{dt}$.")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        A = st.slider("Cubic coefficient ($A$)", -2.0, 2.0, 0.5)
    with col2:
        B = st.slider("Quadratic coefficient ($B$)", -5.0, 5.0, -2.0)
    with col3:
        C = st.slider("Linear coefficient ($C$)", -10.0, 10.0, 4.0)
        
    t = np.linspace(0, 5, 100)
    x = A * t**3 + B * t**2 + C * t
    v = 3 * A * t**2 + 2 * B * t + C
    a = 6 * A * t + 2 * B
    
    st.line_chart(pd.DataFrame({"Position x(t)": x, "Velocity v(t)": v, "Acceleration a(t)": a}, index=t))
    st.success("📝 **How to Solve it Properly:**")
    st.write("1. Take the power-rule derivative of position to get velocity: $v(t) = 3At^2 + 2Bt + C$.")
    st.write("2. Differentiate velocity to get acceleration: $a(t) = 6At + 2B$.")

elif topic == "Air Resistance & Terminal Velocity":
    st.subheader("🪂 AP Physics C Unit 2: Linear Drag ($F_d = -bv$)")
    st.write("Solve the differential equation $m\\frac{dv}{dt} = mg - bv$ for an object falling with linear air resistance.")
    
    col1, col2 = st.columns(2)
    with col1:
        m_drag = st.slider("Mass ($m$) in kg", 1.0, 50.0, 10.0)
    with col2:
        b = st.slider("Drag Coefficient ($b$) in kg/s", 0.5, 20.0, 4.0)
        
    v_term = (m_drag * g) / b
    tau = m_drag / b
    t = np.linspace(0, 5 * tau, 100)
    v_t = v_term * (1 - np.exp(-t / tau))
    
    c1, c2 = st.columns(2)
    c1.metric("Terminal Velocity ($v_T = mg/b$)", f"{v_term:.2f} m/s")
    c2.metric("Time Constant ($\\tau = m/b$)", f"{tau:.2f} s")
    st.line_chart(pd.DataFrame({"Velocity v(t) (m/s)": v_t}, index=t))
    
    st.success("📝 **How to Solve it Properly:**")
    st.write("1. At terminal velocity, net force is zero ($mg - bv_T = 0$), so $v_T = \\frac{mg}{b}$.")
    st.write("2. Separating variables and integrating yields $v(t) = \\frac{mg}{b}(1 - e^{-\\frac{b}{m}t})$.")

elif topic == "Work Done by a Variable Force":
    st.subheader("⚡ AP Physics C Unit 3: Variable Force Work ($W = \\int F(x)\\,dx$)")
    st.write("Calculate work for a position-dependent force $F(x) = k_1 x^2 + k_2 x$ from $x = 0$ to $x_f$.")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        k1 = st.slider("Quadratic term ($k_1$)", -5.0, 5.0, 2.0)
    with col2:
        k2 = st.slider("Linear term ($k_2$)", -10.0, 10.0, 3.0)
    with col3:
        x_f = st.slider("Final Position ($x_f$) in meters", 1.0, 10.0, 4.0)
        
    work = (k1 / 3) * (x_f**3) + (k2 / 2) * (x_f**2)
    st.metric("Total Work Done ($W$)", f"{work:.2f} Joules")
    
    x_arr = np.linspace(0, x_f, 100)
    f_arr = k1 * x_arr**2 + k2 * x_arr
    st.line_chart(pd.DataFrame({"Force F(x) (N)": f_arr}, index=x_arr))
    
    st.success("📝 **How to Solve it Properly:**")
    st.write("1. Integrate $F(x)$ from $0$ to $x_f$: $W = \\int_0^{x_f} (k_1 x^2 + k_2 x)\\,dx = \\frac{k_1}{3}x_f^3 + \\frac{k_2}{2}x_f^2$.")

elif topic == "Variable Force Impulse (Integration)":
    st.subheader("💥 AP Physics C Unit 4: Impulse ($J = \\int F(t)\\,dt$)")
    st.write("Calculate impulse delivered by a triangular/quadratic pulse $F(t) = F_{max}\\sin\\left(\\frac{\\pi t}{T}\\right)$ over duration $T$.")
    
    col1, col2 = st.columns(2)
    with col1:
        F_max = st.slider("Peak Force ($F_{max}$) in N", 10.0, 500.0, 150.0)
    with col2:
        T_dur = st.slider("Pulse Duration ($T$) in s", 0.1, 2.0, 0.5)
        
    impulse = (2 * F_max * T_dur) / np.pi
    st.metric("Total Impulse ($J = \\Delta p$)", f"{impulse:.2f} N·s")
        
    t_arr = np.linspace(0, T_dur, 100)
    f_arr = F_max * np.sin(np.pi * t_arr / T_dur)
    st.line_chart(pd.DataFrame({"Force F(t) (N)": f_arr}, index=t_arr))
    st.success("📝 **How to Solve it Properly:**")
    st.write("1. Impulse equals the area under the force-time curve: $J = \\int_0^T F_{max}\\sin\\left(\\frac{\\pi t}{T}\\right)dt = \\frac{2 F_{max} T}{\\pi}$.")
# ==========================================================
# CHAT BOX / STUDY BUDDY SECTION
# ==========================================================
st.markdown("---")
st.subheader("💬 AP Physics AI Study Buddy")
st.write("Still confused about a variable, vector direction, or math operation above? Ask your virtual study partner!")

user_query = st.text_input("Type your physics question here (e.g., 'Why doesn't amplitude affect a spring?', 'What is buoyancy?'):")

if user_query:
    query_lower = user_query.lower()
    st.markdown("**AI Study Buddy Response:**")
    
    if "amplitude" in query_lower or "spring" in query_lower:
        st.info("💡 Fascinating property of SHM! When you pull a spring further back (increasing amplitude), it has a longer distance to travel. However, pulling it further back also stores significantly more elastic potential energy, which creates a massive restoring force ($F=-kx$). The higher force accelerates the block faster, compensating for the extra distance perfectly. The total cycle time stays identical!")
    elif "energy" in query_lower or "conservation" in query_lower:
        st.info("💡 Conservation of Energy means energy cannot be created or destroyed, only transformed. In mechanics, think of it as an ongoing trade between Potential Energy ($U=mgh$ or $\\frac{1}{2}kx^2$) and Kinetic Energy ($K=\\frac{1}{2}mv^2$). The total mechanical energy score never changes!")
    elif "torque" in query_lower or "pivot" in query_lower:
        st.info("💡 Torque ($\\\\tau = rF\\\\sin\\\\theta$) is simply a turning twist force. To maximize torque, you want to push as far away from the hinge pivot as possible ($r$) and hit it at a perfect 90-degree perpendicular angle!")
    elif "buoy" in query_lower or "archimedes" in query_lower:
        st.info("💡 Buoyant force is literally just the weight of the water an object steps on. If you submerge a 1-cubic-meter block, it pushes away 1 cubic meter of water. Since 1 cubic meter of water weighs about 9800 Newtons, that's exactly how much upward buoyancy force the object gets!")
    else:
        st.info("💡 Keep your core strategies handy! Always draw a neat free-body diagram, isolate your components, track your initial and final system frameworks, and check the math units. Try altering the dropdown sliders to see the formulas update dynamically!")