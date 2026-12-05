""" AME310 Project Part A 
    matlab to python code """

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import streamlit as st

AIR_MASS = 10.0  # kg
R_AIR = 0.287  # kJ/(kg*K)


def calculate(P_1, V_1, T_1, first, second, final_values):
    """Evaluate the original equations; all numerical inputs must be positive."""
    values = [P_1, V_1, T_1, *final_values.values()]
    if not all(np.isfinite(value) and value > 0 for value in values):
        raise ValueError("Enter finite, positive pressures, volumes, and temperatures.")
    if first not in "PVT" or second not in ["N", *[p for p in "PVT" if p != first]]:
        raise ValueError("Choose distinct final-state properties.")
    air_mass = AIR_MASS
    # Calculate final-state properties using the original MATLAB equations.
    var3 = first
    if var3 == "P":
        P_2 = final_values["P"]  # kPa
        var4 = second
        if var4 == "V":
            V_2 = final_values["V"]  # m^3
            T_2 = (P_2 * V_2) / (air_mass * 0.287)  # K
        elif var4 == "T":
            T_2 = final_values["T"]  # K
            # Preserved from source: this equation does not use T_2.
            V_2 = (P_1 / P_2) * V_1
        else:
            V_2 = (P_1 / P_2) * V_1
            T_2 = (P_2 * V_2) / (air_mass * 0.287)
    elif var3 == "V":
        V_2 = final_values["V"]
        var4 = second
        if var4 == "P":
            P_2 = final_values["P"]
            T_2 = (P_2 * V_2) / (air_mass * 0.287)
        elif var4 == "T":
            T_2 = final_values["T"]
            # Preserved from source: this equation does not use T_2.
            P_2 = (V_1 / V_2) * P_1
        else:
            P_2 = (V_1 / V_2) * P_1
            T_2 = (P_2 * V_2) / (air_mass * 0.287)
    else:
        # As in MATLAB, all other responses take the temperature branch.
        T_2 = final_values["T"]
        var4 = second
        if var4 == "P":
            P_2 = final_values["P"]
            # Preserved from source: this equation does not use P_2.
            V_2 = T_2 * (V_1 / T_1)
        elif var4 == "V":
            V_2 = final_values["V"]
            # Preserved from source: this equation does not use V_2.
            P_2 = T_2 * (P_1 / T_1)
        else:
            P_2 = T_2 * (P_1 / T_1)
            V_2 = T_2 * (V_1 / T_1)

    cp = 1.004  # kJ/(kg*K)
    cv = 0.717  # kJ/(kg*K)

    if V_2 - V_1 == 0:
        Q = air_mass * cv * (T_2 - T_1)  # heat transfer, kJ
        W = 0.0  # boundary work, kJ
        U = Q  # change in internal energy, kJ
    elif P_2 - P_1 == 0:
        Q = air_mass * cp * (T_2 - T_1)
        W = P_1 * (V_2 - V_1)
        U = Q - W
    elif P_1 * V_1 == P_2 * V_2:  # n = 1
        W = P_1 * V_1 * np.log(V_2 / V_1)
        Q = W
        U = 0.0
    else:
        n = np.log(P_1 / P_2) / np.log(V_2 / V_1)
        gamma = cp / cv
        W = (P_2 * V_2 - P_1 * V_1) / (1 - n)
        Q = ((gamma - n) / (gamma - 1)) * W
        U = air_mass * cv * (T_2 - T_1)

    result = dict(P_2=P_2, V_2=V_2, T_2=T_2, Q=Q, W=W, U=U)
    if not all(np.isfinite(value) for value in result.values()):
        raise ValueError("These inputs produce nonfinite results. Check the state values.")
    if min(P_2, V_2, T_2) <= 0:
        raise ValueError("The calculated final state must be positive.")
    return result


 def ame310_projectpartA():
    st.set_page_config(page_title="Piston-Cylinder Calculator", layout="centered")
    st.title("Piston-Cylinder Calculator")
    st.caption("Closed air system · mass = 10 kg · ideal gas · constant specific heats")
    st.info("Assumptions of the model: all gas molecules have same shape and mass, all collisions between molecules are elastic, no leakage, quasi-static piston motion, moving boundary, energy transfer permitted, continuum assumption")

    st.subheader("Initial state")
    initial = {}
    labels = {"P": "Pressure (kPa)", "V": "Volume (m³)", "T": "Temperature (K)"}
    defaults = {"P": 100.0, "V": 10.0, "T": 1000.0 / (AIR_MASS * R_AIR)}
    for col, prop in zip(st.columns(3), "PVT"):
        with col:
            initial[prop] = st.number_input(labels[prop], min_value=0.000001,
                                            value=defaults[prop], format="%.6f", key=f"initial_{prop}")

    st.subheader("Final state")
    first = st.selectbox("First property to change", list("PVT"), key="first")
    second = st.selectbox("Second property to change", ["N"] + [p for p in "PVT" if p != first],
                          format_func=lambda value: "None (original MATLAB rule)" if value == "N" else value,
                          key=f"second_{first}")
    final_values = {}
    for prop in [first] + ([] if second == "N" else [second]):
        final_values[prop] = st.number_input("Final " + labels[prop].lower(), min_value=0.000001,
                                             value=defaults[prop], format="%.6f", key=f"final_{prop}")
    linear = st.checkbox("Draw a straight process path", value=True, key="linear")
    st.caption("Results update when you change an input.")

    try:
        with np.errstate(all="raise"):
            result = calculate(initial["P"], initial["V"], initial["T"], first, second, final_values)
    except (ValueError, ZeroDivisionError, FloatingPointError, OverflowError) as error:
        st.error(f"Cannot calculate these inputs: {error}")
        return

    for name, state in [("Initial", initial),
                        ("Final", {p: result[f"{p}_2"] for p in "PVT"})]:
        if not np.isclose(state["P"] * state["V"], AIR_MASS * R_AIR * state["T"], rtol=1e-6, atol=1e-9):
            st.warning(f"{name} state does not satisfy PV = mRT for 10 kg of air with R = 0.287. "
                       "The displayed results still follow the original equations.")

    st.subheader("Results")
    for columns, entries in [(st.columns(3), [("P₂", "P_2", "kPa"), ("V₂", "V_2", "m³"), ("T₂", "T_2", "K")]),
                             (st.columns(3), [("Heat Q", "Q", "kJ"), ("Work W", "W", "kJ"), ("ΔU", "U", "kJ")])]:
        for col, (label, key, unit) in zip(columns, entries):
            col.metric(label, f"{result[key]:.2f} {unit}")

    fig, ax = plt.subplots()
    try:
        ax.plot(initial["V"], initial["P"], "r*", markersize=12, label="State 1")
        ax.plot(result["V_2"], result["P_2"], "b*", markersize=12, label="State 2")
        if linear:
            volumes = np.linspace(initial["V"], result["V_2"], 50)
            pressures = np.linspace(initial["P"], result["P_2"], 50)
            ax.plot(volumes, pressures, "k-", linewidth=1, label="Process path")
        else:
            st.info("Only the endpoints are shown. The nonlinear path requires more information.")
        ax.set(xlabel="Volume (m³)", ylabel="Pressure (kPa)", title="P–V diagram")
        ax.minorticks_on()
        ax.grid(True, which="major")
        ax.grid(True, which="minor", alpha=0.25)
        ax.legend()
        fig.tight_layout()
        st.pyplot(fig)
    finally:
        plt.close(fig)


if __name__ == "__ame310_projectpartA__":
    ame310_projectpartA()
