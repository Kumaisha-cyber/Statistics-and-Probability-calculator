import math
import statistics
from collections import Counter

import matplotlib.pyplot as plt
import streamlit as st

st.set_page_config(page_title="Statistics & Probability Calculator", page_icon="📊", layout="wide")

st.title("📊 Statistics and Probability Calculator")
st.caption("A simple interactive tool for descriptive statistics and basic probability.")

statistics_tab, probability_tab = st.tabs(["📈 Statistics", "🎲 Probability"])

with statistics_tab:
    st.subheader("Descriptive Statistics")
    raw_data = st.text_input("Enter numbers separated by commas", "10, 20, 20, 30, 40")
    try:
        values = [float(item.strip()) for item in raw_data.split(",") if item.strip()]
        if not values:
            raise ValueError("Please enter at least one number.")

        ordered = sorted(values)
        counts = Counter(values)
        highest_frequency = max(counts.values())
        modes = sorted([number for number, count in counts.items() if count == highest_frequency]) if highest_frequency > 1 else []

        mean_value = statistics.mean(values)
        median_value = statistics.median(values)
        data_range = max(values) - min(values)

        c1, c2, c3 = st.columns(3)
        c1.metric("Mean", f"{mean_value:.4f}")
        c2.metric("Median", f"{median_value:.4f}")
        c3.metric("Mode", ", ".join(f"{m:g}" for m in modes) if modes else "No mode")

        c4, c5, c6 = st.columns(3)
        c4.metric("Minimum", f"{min(values):g}")
        c5.metric("Maximum", f"{max(values):g}")
        c6.metric("Range", f"{data_range:g}")

        st.markdown("#### Variance and Standard Deviation")
        if len(values) >= 2:
            a, b = st.columns(2)
            a.metric("Population variance", f"{statistics.pvariance(values):.4f}")
            b.metric("Population standard deviation", f"{statistics.pstdev(values):.4f}")
            a, b = st.columns(2)
            a.metric("Sample variance", f"{statistics.variance(values):.4f}")
            b.metric("Sample standard deviation", f"{statistics.stdev(values):.4f}")
        else:
            st.info("Enter at least two values to calculate sample and population variance.")

        with st.expander("View sorted data and frequency table"):
            st.write(ordered)
            st.dataframe(
                [{"Value": number, "Frequency": counts[number]} for number in sorted(counts)],
                use_container_width=True,
                hide_index=True,
            )

        st.markdown("#### Data Distribution")
        fig, ax = plt.subplots()
        ax.hist(values, bins="auto", edgecolor="black")
        ax.set_xlabel("Value")
        ax.set_ylabel("Frequency")
        ax.set_title("Histogram")
        st.pyplot(fig)
        plt.close(fig)

    except ValueError as error:
        st.error(f"Invalid input: {error}")
    except Exception as error:
        st.error(f"Could not calculate the statistics: {error}")

with probability_tab:
    st.subheader("Probability Calculator")
    st.write("For equally likely outcomes, probability = favourable outcomes / total outcomes.")
    left, right = st.columns(2)
    favourable = left.number_input("Favourable outcomes", min_value=0, value=1, step=1)
    total = right.number_input("Total possible outcomes", min_value=1, value=6, step=1)

    if favourable > total:
        st.error("Favourable outcomes cannot be greater than total outcomes.")
    else:
        probability = favourable / total
        st.metric("Probability", f"{probability:.4f}")
        st.metric("Percentage", f"{probability * 100:.2f}%")
        st.write(f"Fraction: **{favourable}/{total}**")

    st.divider()
    st.subheader("Permutation and Combination")
    n = st.number_input("Enter n", min_value=0, max_value=170, value=5, step=1)
    r = st.number_input("Enter r", min_value=0, max_value=170, value=2, step=1)
    if r > n:
        st.error("r must be less than or equal to n.")
    else:
        p_col, c_col = st.columns(2)
        p_col.metric("Permutation (nPr)", f"{math.perm(int(n), int(r)):,}")
        c_col.metric("Combination (nCr)", f"{math.comb(int(n), int(r)):,}")

st.divider()
st.caption("Educational project • Python + Streamlit")
