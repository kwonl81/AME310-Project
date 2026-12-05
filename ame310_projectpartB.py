""" AME310 Project Part B 
    matlab to python code """
    
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import streamlit as st
from PIL import Image

R_AIR = 0.287  # kJ/(kg*K)


def positive(values):
    if not all(np.isfinite(v) and v > 0 for v in values):
        raise ValueError("All state properties must be finite and positive.")


def draw_path(ax, volumes, pressures, title):
    for index, (v, p, color) in enumerate(zip(volumes, pressures, "rbg"), 1):
        ax.plot(v, p, color + "*", markersize=12, label=f"State {index}")
    for index in range(len(volumes) - 1):
        ax.plot(np.linspace(volumes[index], volumes[index + 1], 100),
                np.linspace(pressures[index], pressures[index + 1], 100),
                "k-", linewidth=1, label="Process path" if index == 0 else None)
    ax.set(xlabel="Volume (m³)", ylabel="Pressure (kPa)", title=title)
    ax.minorticks_on()
    ax.grid(True, which="major")
    ax.grid(True, which="minor", alpha=0.25)
    ax.legend()


def calculate(AP_1, AV_1, AT_1, BP_1, BV_1, BT_1):
    positive([AP_1, AV_1, AT_1, BP_1, BV_1, BT_1])
    # Both masses start at zero in MATLAB, so its mass-calculation block runs.
    massA = AP_1 * AV_1 / (R_AIR * AT_1)
    massB = BP_1 * BV_1 / (R_AIR * BT_1)
    T_2 = (massA * AT_1 + massB * BT_1) / (massA + massB)
    P_2 = (massA + massB) * R_AIR * T_2 / (AV_1 + BV_1)
    AV_2 = R_AIR * T_2 * massA / P_2
    BV_2 = R_AIR * T_2 * massB / P_2
    result = dict(massA=massA, massB=massB, T_2=T_2, P_2=P_2, AV_2=AV_2, BV_2=BV_2)
    positive(result.values())
    return result


def ame310_projectpartB():
    st.set_page_config(page_title="AME 310 — Part B")
    st.title("Part B · Two Air Compartments")
    st.caption("Ideal gas · constant specific heats · massless piston · linear plotted paths")
    st.info("Assumptions of the model: all gas molecules have same shape and mass, all collisions between molecules are elastic, no leakage, quasi-static piston motion, moving boundary, energy transfer permitted, continuum assumption")
    inputs = {}
    for side, col in zip("AB", st.columns(2)):
        with col:
            st.subheader(f"Side {side}: initial state")
            for prop, unit, value in [("P", "kPa", 1000.0 if side == "A" else 1500.0),
                                      ("V", "m³", 1.0), ("T", "K", 300.0 if side == "A" else 600.0)]:
                key = f"{side}{prop}_1"
                inputs[key] = st.number_input(f"{side} {prop}₁ ({unit})", min_value=0.000001,
                                              value=value, format="%.6f", key=key)
    with st.expander("Model notes"):
        st.write("This model is based on textbook problem 3.96 shown below."
                 "There are specific initial conditions that should be inputted in order to receive the correct output in relation to the problem."
                 "However, feel free to try any numbers.")
        
        image = Image.open('textbook396.jpg')
        st.image(image, caption='Textbook problem 3.96')

    try:
        with np.errstate(all="raise"):
            result = calculate(**inputs)
    except (ValueError, ZeroDivisionError, FloatingPointError, OverflowError) as error:
        st.error(f"Cannot calculate these inputs: {error}")
        return
    for col, (label, key, unit) in zip(st.columns(2), [("Mass A", "massA", "kg"), ("Mass B", "massB", "kg")]):
        col.metric(label, f"{result[key]:.2f} {unit}")
    for col, (label, key, unit) in zip(st.columns(2), [("Final pressure", "P_2", "kPa"), ("Final temperature", "T_2", "K")]):
        col.metric(label, f"{result[key]:.2f} {unit}")
    st.write(f"Final volumes: A = {result['AV_2']:.6f} m³; B = {result['BV_2']:.6f} m³")
    fig, axes = plt.subplots(2, 1, figsize=(7, 8))
    try:
        for side, ax in zip("AB", axes):
            draw_path(ax, [inputs[f"{side}V_1"], result[f"{side}V_2"]],
                      [inputs[f"{side}P_1"], result["P_2"]], f"P–V diagram: mass {side}")
        fig.tight_layout()
        st.pyplot(fig)
    finally:
        plt.close(fig)


if __name__ == "__ame310_projectpartB__":
    ame310_projectpartB()
