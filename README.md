# 🔢 Matrix Statistical Analysis with NumPy

## 📝 Project Description

This project contains a single function, `calculate()`, designed to take a list of **nine numbers**, transform it into a **$3 \times 3$ NumPy matrix**, and compute a comprehensive set of descriptive statistics.

The function returns a dictionary that allows for the analysis of the data distribution across **rows** (`axis=1`), **columns** (`axis=0`), and the **entire dataset** (`flattened`).

---

## ⚙️ Installation

This project only requires the fundamental Python library for scientific computing.

1.  **Install NumPy:**
    ```bash
    pip install numpy
    ```

---

## 🚀 Usage of the Function

The `calculate()` function must be called with a list containing **exactly nine numbers**.

### Input Requirements

* **Type:** `list`
* **Size:** Exactly 9 elements.

### Output Structure

The function returns a dictionary where each key is a statistic, and its value is a list of three elements following this strict order:

| Position | Calculation | Description |
| :---: | :--- | :--- |
| **`[0]`** | **`axis=0`** | Statistics calculated **by column**. |
| **`[1]`** | **`axis=1`** | Statistics calculated **by row**. |
| **`[2]`** | **`flattened`** | Statistic calculated over the **entire matrix** (a single scalar value). |

### Execution Example

```python
import numpy as np
from main_script import calculate # Assuming the function is in main_script.py

# Input data: 9 elements
data = [0, 1, 2, 3, 4, 5, 6, 7, 8]

try:
    results = calculate(data)
    # Print results (using pprint or a Pandas DataFrame is recommended for clarity)
    import pprint
    pprint.pprint(results)

except ValueError as e:
    print(f"Error: {e}")
