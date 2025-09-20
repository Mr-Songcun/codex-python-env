import numpy as np
import pandas as pd
import requests
import matplotlib.pyplot as plt

def test_numpy():
    arr = np.array([1, 2, 3])
    return arr ** 2

def test_pandas():
    df = pd.DataFrame({"name": ["Alice", "Bob"], "score": [90, 85]})
    return df

def test_requests():
    r = requests.get("https://httpbin.org/get")
    return r.status_code

if __name__ == "__main__":
    print("✅ Numpy 测试:", test_numpy())
    print("✅ Pandas 测试:\n", test_pandas())
    print("✅ Requests 测试:", test_requests())

    # 简单绘图测试
    plt.plot([1, 2, 3], [1, 4, 9])
    plt.title("Matplotlib Test")
    plt.savefig("plot.png")
    print("✅ Matplotlib 测试: 已生成 plot.png")
