import textwrap
from types import ModuleType

print("\nLOADING STATUS: Loading programs...\n")
print("Checking dependencies:")


# method to fetch data from JSONPLACEHOLDER public api
def post_fetching() -> None:
    try:
        response = req.get("https://jsonplaceholder.typicode.com/posts/1")
        response.raise_for_status()
        fetch_res = response.json()

        width = 60
        wrap_width = 50
        label_width = 10

        print("\n" + "=" * width)
        print(" POST DETAILS ".center(width, "+"))
        print("=" * width)

        print(f"{'Author:':<{label_width}} Someone_2589")
        print(f"{'Title:':<{label_width}} {fetch_res['title'].title()}")
        print("-" * width)

        body_wrapped = textwrap.fill(fetch_res["body"], width=wrap_width)

        indented_body = textwrap.indent(body_wrapped, " " * label_width)

        print(f"{'Body:':<{label_width}}")
        print(indented_body)

        print("=" * width + "\n")

    except Exception as e:
        print(f"Error occurred while contacting API: {e}")


# Use numpy to initialize an array for the numerical price data,
# demonstrating integration of external mathematical libraries.
def matrix_data(plt: ModuleType) -> None:
    data = {
        "Product": ["Laptop", "Mouse", "Keyboard", "Monitor", "gaming chair"],
        "Price": np.array([8799, 249, 429, 2399, 2199]),
        "In_Stock": [True, True, False, True, True],
    }

    d_frame = pd.DataFrame(data)
    plt.bar(d_frame["Product"].str.title(), d_frame["Price"], color="red")

    plt.title("Product Price Analysis", fontsize=14)
    plt.xlabel("Product Name", fontsize=12)
    plt.ylabel("Price (Units)", fontsize=12)
    plt.grid(axis="y", linestyle="-.", alpha=0.7)

    plt.savefig("matrix_analysis.png")
    print(d_frame)


try:
    err = False
    try:
        import numpy as np

        print(
            f"[OK] {np.__name__} ({np.__version__}) "
            "- Data manipulation ready"
        )
    except Exception as e:
        print(
            f"[KO]: {e} | "
            "please run pip install -r requirements.txt "
            "before running the program"
        )
        err = True
    try:
        import pandas as pd

        print(
            f"[OK] {pd.__name__} ({pd.__version__}) "
            "- Data manipulation ready"
        )
    except Exception as e:
        print(
            f"[KO]: {e} | "
            "please run pip install -r requirements.txt "
            "before running the program"
        )
        err = True
    try:
        import requests as req

        print(
            f"[OK] {req.__name__} ({req.__version__}) "
            "- Network access ready"
        )
    except Exception as e:
        print(
            f"[KO]: {e} | "
            "please run pip install -r requirements.txt "
            "before running the program"
        )
        err = True
    try:
        import matplotlib as plt

        print(
            f"[OK] {plt.__name__} ({plt.__version__}) " "- Visualization ready"
        )

    except Exception as e:
        print(
            f"[KO]: {e} | "
            "please run pip install -r requirements.txt "
            "before running the program"
        )
        err = True
    if err is True:
        raise Exception("you need all the modules to start the simulation")
    print("\nAnalyzing Matrix data...\n")
    import matplotlib.pyplot as pss

    matrix_data(pss)
    print()
    print("Processing 1000 data points...\n")
    post_fetching()
    print("Generating visualization...")
    import time

    time.sleep(3)
    print("\nAnalysis complete!")
    print("Results saved to: matrix_analysis.png")

except Exception as e:
    print(e)
