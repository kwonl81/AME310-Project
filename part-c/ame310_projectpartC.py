""" AME310 Project Part C 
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


def calculate(V_1, T_1, first2, second2, values2, first3, second3, values3):
    positive([V_1, T_1, *values2.values(), *values3.values()])
    for first, second, values in [(first2, second2, values2), (first3, second3, values3)]:
        if first not in ("P", "V", "T") or second not in ["N"] + [p for p in "PVT" if p != first]:
            raise ValueError("Choose distinct properties for each state.")
        if first not in values or (second != "N" and second not in values):
            raise ValueError("Enter each selected state property.")
    air_mass = 5.0
    P_0 = 100.0
    V_0 = 0.0
    P_1 = (air_mass*0.287*T_1)/V_1
    # state 2 calculations
    c = (P_1-P_0)/(V_1-V_0)  # spring constant, kPa/m^3
    var3 = first2
    if var3 == "P":
        P_2 = values2["P"]  # kPa
        var4 = second2
        if var4 == "V":
            V_2 = values2["V"]  # m^3
            T_2 = (P_2*V_2)/(air_mass*0.287)  # ideal gas equation, K
        elif var4 == "T":
            T_2 = values2["T"]  # K
            V_2 = (P_1/P_2)*V_1  # ideal gas equation, m^3
        else:
            V_2 = (P_1/P_2)*V_1
            T_2 = (P_2*V_2)/(air_mass*0.287)
    elif var3 == "V":
        V_2 = values2["V"]
        var4 = second2
        if var4 == "P":
            P_2 = values2["P"]
            T_2 = (P_2*V_2)/(air_mass*0.287)
        elif var4 == "T":
            T_2 = values2["T"]
            P_2 = (V_1/V_2)*P_1
        else:
            P_2 = P_0 + c*V_2
            T_2 = (P_2*V_2)/(air_mass*0.287)
    else:
        T_2 = values2["T"]
        var4 = second2
        if var4 == "P":
            P_2 = values2["P"]
            V_2 = T_2*(V_1/T_1)
        elif var4 == "V":
            V_2 = values2["V"]
            P_2 = T_2*(P_1/T_1)
        else:
            P_2 = T_2*(P_1/T_1)
            V_2 = T_2*(V_1/T_1)
    cp = 1.004  # specific heat, kJ/kg*K
    cv = 0.717  # specific heat, kJ/kg*K
    if V_2-V_1 == 0:
        W1 = 0  # work, kJ
    elif P_2-P_1 == 0:
        W1 = P_1*(V_2-V_1)
    elif c != 0:  # sees if there's a spring constant if c is nonzero
        W1 = 0.5*(P_2+P_1)*(V_2-V_1)
    elif P_1*V_1 == P_2*V_2:  # when n = 1
        W1 = P_1*V_1*np.log(V_2/V_1)
    else:
        n = (np.log(P_1/P_2))/np.log(V_2/V_1)
        W1 = (P_2*V_2-P_1*V_1)/(1-n)
    # state 3
    var5 = first3
    if var5 == "P":
        P_3 = values3["P"]  # kPa
        var6 = second3
        if var6 == "V":
            V_3 = values3["V"]  # m^3
            T_3 = (P_3*V_3)/(air_mass*0.287)  # K
        elif var6 == "T":
            T_3 = values3["T"]
            V_3 = (P_2/P_3)*V_2
        else:
            V_3 = (P_3-P_2)/(2*c) + V_2  # rearrange spring equation for V2
            T_3 = (P_3*V_3)/(air_mass*0.287)
    elif var5 == "V":
        V_3 = values3["V"]
        var6 = second3
        if var6 == "P":
            P_3 = values3["P"]
            T_3 = (P_3*V_3)/(air_mass*0.287)
        elif var6 == "T":
            T_3 = values3["T"]
            P_3 = (V_2/V_3)*P_2
        else:
            P_3 = P_2 + 2*c*V_3
            T_3 = (P_3*V_3)/(air_mass*0.287)
    else:
        T_3 = values3["T"]
        var6 = second3
        if var6 == "P":
            P_3 = values3["P"]
            V_3 = T_3*(V_2/T_2)
        elif var6 == "V":
            V_3 = values3["V"]
            P_3 = T_3*(P_2/T_2)
        else:
            P_3 = T_3*(P_2/T_2)
            V_3 = T_3*(V_2/T_2)
    if V_2-V_1 == 0:
        W2 = 0  # work, kJ
    elif P_2-P_1 == 0:
        W2 = P_3*(V_3-V_2)
    elif c != 0:
        W2 = 0.5*(P_3+P_2)*(V_3-V_2)
    elif P_2*V_2 == P_3*V_3:  # when n = 1
        W2 = P_2*V_2*np.log(V_3/V_3)
    else:
        n = (np.log(P_2/P_3))/np.log(V_3/V_2)
        W2 = (P_3*V_3-P_2*V_2)/(1-n)
    totalW = W1 + W2
    result = dict(P_1=P_1, V_1=V_1, T_1=T_1, P_2=P_2, V_2=V_2, T_2=T_2,
                  P_3=P_3, V_3=V_3, T_3=T_3, c=c, W1=W1, W2=W2, totalW=totalW)
    if not all(np.isfinite(value) for value in result.values()):
        raise ValueError("Calculated values are not finite; check the inputs.")
    positive(result[f"{p}_{s}"] for s in (1, 2, 3) for p in "PVT")
    return result


def state_inputs(state):
    st.subheader(f"State {state}")
    first = st.selectbox("First property", list("PVT"), index=1 if state == 2 else 0,
                         key=f"first_{state}")
    second = st.selectbox("Second property", ["N"] + [p for p in "PVT" if p != first],
                          format_func=lambda p: "None (original MATLAB rule)" if p == "N" else p,
                          key=f"second_{state}_{first}")
    defaults = {2: {"P": 600.0, "V": 1.5, "T": 600.0},
                3: {"P": 800.0, "V": 2.0, "T": 900.0}}
    units = {"P": "kPa", "V": "m³", "T": "K"}
    values = {}
    for prop in [first] + ([] if second == "N" else [second]):
        values[prop] = st.number_input(f"State {state} {prop} ({units[prop]})", min_value=0.000001,
                                       value=defaults[state][prop], format="%.6f", key=f"value_{state}_{prop}")
    return first, second, values


def main():
    st.set_page_config(page_title="Two Spring Piston-Cylinder")
    st.title("Part C · Piston-Cylinder with Two Springs")
    st.caption("Air mass = 5 kg · atmospheric pressure = 100 kPa · ideal gas")
    st.info("Assumptions of the model: all gas molecules have same shape and mass, all collisions between molecules are elastic, no leakage, quasi-static piston motion, moving boundary, energy transfer permitted, continuum assumption")
    with st.expander("Model notes"):
        st.write("This model is based on textbook problem 4.129 shown below. "
                 "There are specific initial conditions that should be inputted in order to receive the correct output in relation to the problem. "
                 "This problem has some adaptations to the original text to make it compatible with an ideal gas method. "
                 "The quality should be ignored and the mass of the air is to be 5 kg, stated above in the caption. "
                 "However, feel free to try any numbers.")
        image = Image.open('part-c/textbook4129.jpg')
        st.image(image, caption='Textbook problem 4.129')
    st.subheader("State 1")
    V_1 = st.number_input("Initial volume (m³)", min_value=0.000001, value=1.0, format="%.6f", key="V_1")
    T_1 = st.number_input("Initial temperature (K)", min_value=0.000001, value=300.0, format="%.6f", key="T_1")
    state_columns = st.columns(2)
    with state_columns[0]:
        first2, second2, values2 = state_inputs(2)
    with state_columns[1]:
        first3, second3, values3 = state_inputs(3)
    
    try:
        with np.errstate(all="raise"):
            result = calculate(V_1, T_1, first2, second2, values2, first3, second3, values3)
    except (ValueError, ZeroDivisionError, FloatingPointError, OverflowError) as error:
        st.error(f"Cannot calculate these inputs: {error}. A zero spring slope cannot be used in the pressure-only state-3 rule.")
        return
    for state in (1, 2, 3):
        if not np.isclose(result[f"P_{state}"] * result[f"V_{state}"],
                          5.0 * R_AIR * result[f"T_{state}"], rtol=1e-6, atol=1e-9):
            st.warning(f"State {state} does not satisfy PV = mRT; values follow the original equations.")
    if result['c'] < 0:
        st.warning("The calculated pressure–volume spring slope is negative; check the initial state.")
    st.subheader("Calculated states")
    for state, col in zip((1, 2, 3), st.columns(3)):
        with col:
            st.write(f"**State {state}**")
            for prop, unit in [("P", "kPa"), ("V", "m³"), ("T", "K")]:
                st.metric(f"{prop}{state}", f"{result[f'{prop}_{state}']:.2f} {unit}")
    st.caption(f"Pressure at second-spring contact (P₂): {result['P_2']:.2f} kPa. ")
    for col, key, label in zip(st.columns(3), ("W1", "W2", "totalW"), ("Work 1 → 2", "Work 2 → 3", "Total work")):
        col.metric(label, f"{result[key]:.2f} kJ")
    fig, ax = plt.subplots()
    try:
        draw_path(ax, [result[f"V_{s}"] for s in (1, 2, 3)],
                  [result[f"P_{s}"] for s in (1, 2, 3)], "P–V diagram")
        fig.tight_layout()
        st.pyplot(fig)
    finally:
        plt.close(fig)


if __name__ == "__main__":
    main()
