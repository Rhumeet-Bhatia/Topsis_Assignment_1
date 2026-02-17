import sys
import os
import pandas as pd
import numpy as np

def abort(message):
    print("Error:", message)
    sys.exit(1)

def load_file(path):
    if path.lower().endswith(".csv"):
        return pd.read_csv(path)
    if path.lower().endswith((".xls", ".xlsx")):
        return pd.read_excel(path)
    abort("Input file must be .csv or .xlsx")

def check_inputs(path, weights_str, impacts_str):
    if not os.path.isfile(path):
        abort("Input file not found.")
    df = load_file(path)
    if df.shape[1] < 3:
        abort("Input file must contain three or more columns including the candidate column.")
    data = df.iloc[:, 1:].copy()
    for col in data.columns:
        converted = pd.to_numeric(data[col], errors="coerce")
        if converted.isnull().any():
            abort(f"Column '{col}' contains non-numeric values.")
        data[col] = converted
    try:
        weights = [float(w.strip()) for w in weights_str.split(",")]
    except Exception:
        abort("Weights must be numeric and comma separated.")
    impacts = [i.strip() for i in impacts_str.split(",")]
    if len(weights) != data.shape[1] or len(impacts) != data.shape[1]:
        abort("Number of weights and impacts must match the number of criteria columns.")
    if not all(i in ["+", "-"] for i in impacts):
        abort("Impacts must be either + or -.")
    return df, weights, impacts

def compute_topsis(df, weights, impacts, out_path):
    matrix = df.iloc[:, 1:].apply(pd.to_numeric, errors="coerce").to_numpy(dtype=float)
    denom = np.sqrt((matrix ** 2).sum(axis=0))
    if np.any(denom == 0):
        abort("One or more criteria columns contain all zero values.")
    normalized = matrix / denom
    weighted = normalized * np.array(weights)
    ncols = weighted.shape[1]
    v_best = np.zeros(ncols)
    v_worst = np.zeros(ncols)
    for j in range(ncols):
        col = weighted[:, j]
        if impacts[j] == "+":
            v_best[j] = col.max()
            v_worst[j] = col.min()
        else:
            v_best[j] = col.min()
            v_worst[j] = col.max()
    s_best = np.sqrt(((weighted - v_best) ** 2).sum(axis=1))
    s_worst = np.sqrt(((weighted - v_worst) ** 2).sum(axis=1))
    score = s_worst / (s_best + s_worst)
    df["Topsis Score"] = np.round(score, 4)
    df["Rank"] = df["Topsis Score"].rank(method="dense", ascending=False).astype(int)
    try:
        df.to_csv(out_path, index=False)
    except Exception as e:
        abort(f"Failed to save output file: {e}")
    print(f"Results successfully saved to '{out_path}'.")

def main():
    if len(sys.argv) != 5:
        print("Error: Invalid number of parameters.")
        print("Usage: python <program.py> <InputDataFile> <Weights> <Impacts> <ResultFileName>")
        sys.exit(1)
    input_path = sys.argv[1]
    weights_arg = sys.argv[2]
    impacts_arg = sys.argv[3]
    output_path = sys.argv[4]
    df, weights, impacts = check_inputs(input_path, weights_arg, impacts_arg)
    compute_topsis(df, weights, impacts, output_path)

if __name__ == "__main__":
    main()
