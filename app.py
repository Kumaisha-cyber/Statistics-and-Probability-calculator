import csv
import io
import math

import matplotlib.pyplot as plt
import streamlit as st

from calculations import descriptive_statistics, probability, permutations, combinations

st.set_page_config(page_title="Statistics & Probability Calculator", page_icon="📊", layout="wide")
st.title("📊 Statistics and Probability Calculator")
st.markdown("**An interactive Python application** to explore data and solve basic probability problems.")
st.caption("Enter your values, calculate results, and download a report.")

with st.sidebar:
    st.header("Project Menu")
    page = st.radio("Choose a calculator", ["Descriptive Statistics", "Probability", "Permutations & Combinations"])
    st.divider()
    st.info("Tip: Separate data values with commas. Example: 10, 20, 20, 30, 40")
    st.caption("Built with Python • Streamlit • Matplotlib")

if page == "Descriptive Statistics":
    st.header("📈 Descriptive Statistics")
    raw = st.text_area("Enter numerical data (comma-separated)", "10, 20, 20, 30, 40", height=90)
    if st.button("Calculate Statistics", type="primary"):
        try:
            values = [float(x.strip()) for x in raw.split(",") if x.strip()]
            if not values:
                raise ValueError("Please enter at least one number.")
            result = descriptive_statistics(values)
            st.success(f"Successfully analysed {result['count']} data value(s).")
            c1, c2, c3 = st.columns(3)
            c1.metric("Mean", f"{result['mean']:.4f}")
            c2.metric("Median", f"{result['median']:.4f}")
            c3.metric("Mode", ", ".join(f"{x:g}" for x in result["modes"]) if result["modes"] else "No mode")
            c1, c2, c3 = st.columns(3)
            c1.metric("Minimum", f"{result['minimum']:g}")
            c2.metric("Maximum", f"{result['maximum']:g}")
            c3.metric("Range", f"{result['range']:g}")
            if result["count"] >= 2:
                st.subheader("Variance and Standard Deviation")
                a, b = st.columns(2)
                a.metric("Population variance", f"{result['population_variance']:.4f}")
                b.metric("Population standard deviation", f"{result['population_stddev']:.4f}")
                a, b = st.columns(2)
                a.metric("Sample variance", f"{result['sample_variance']:.4f}")
                b.metric("Sample standard deviation", f"{result['sample_stddev']:.4f}")
            st.subheader("Frequency Distribution")
            st.dataframe([{"Value": x, "Frequency": count} for x, count in result["frequency"]], use_container_width=True, hide_index=True)
            fig, ax = plt.subplots()
            ax.hist(values, bins="auto", edgecolor="black")
            ax.set(title="Histogram of Input Data", xlabel="Value", ylabel="Frequency")
            st.pyplot(fig)
            plt.close(fig)
            report = io.StringIO()
            writer = csv.writer(report)
            writer.writerow(["Statistic", "Result"])
            for key, value in result.items():
                writer.writerow([key, value])
            st.download_button("⬇️ Download results as CSV", report.getvalue(), "statistics_report.csv", "text/csv")
        except (ValueError, TypeError) as error:
            st.error(f"Invalid input: {error}")

elif page == "Probability":
    st.header("🎲 Probability Calculator")
    st.write("For equally likely outcomes: P(E) = favourable outcomes ÷ total possible outcomes.")
    c1, c2 = st.columns(2)
    favourable = c1.number_input("Favourable outcomes", min_value=0, value=1, step=1)
    total = c2.number_input("Total possible outcomes", min_value=1, value=6, step=1)
    if st.button("Calculate Probability", type="primary"):
        try:
            p = probability(int(favourable), int(total))
            a, b = st.columns(2)
            a.metric("Probability (decimal)", f"{p:.4f}")
            b.metric("Probability (percentage)", f"{p * 100:.2f}%")
            st.write(f"**Fraction:** {int(favourable)}/{int(total)}")
        except ValueError as error:
            st.error(str(error))

else:
    st.header("🔢 Permutations and Combinations")
    st.latex(r"{}^nP_r = \frac{n!}{(n-r)!} \qquad {}^nC_r = \frac{n!}{r!(n-r)!}")
    a, b = st.columns(2)
    n = a.number_input("Enter n", min_value=0, max_value=170, value=5, step=1)
    r = b.number_input("Enter r", min_value=0, max_value=170, value=2, step=1)
    if st.button("Calculate nPr and nCr", type="primary"):
        if r > n:
            st.error("r must be less than or equal to n.")
        else:
            x, y = st.columns(2)
            x.metric("Permutation (nPr)", f"{permutations(int(n), int(r)):,}")
            y.metric("Combination (nCr)", f"{combinations(int(n), int(r)):,}")

st.divider()
st.caption("Statistics and Probability Calculator | Academic Python Project")
