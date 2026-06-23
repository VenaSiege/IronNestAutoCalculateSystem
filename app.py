"""铁巢自动化火控计算机"""

from __future__ import annotations

import tkinter as tk
from tkinter import ttk


CHARGE_RULES = {
    1: {"max_distance": 5.0, "slope": 12.0},
    2: {"max_distance": 10.0, "slope": 6.0},
    3: {"max_distance": 15.0, "slope": 4.0},
    4: {"max_distance": 20.0, "slope": 3.0},
    5: {"max_distance": 25.0, "slope": 2.4},
    6: {"max_distance": 30.0, "slope": 2.0},
}


def calculate_elevation(charge_count: int, distance_km: float) -> float:
    """按装药规则计算仰角。"""
    rule = CHARGE_RULES.get(charge_count)
    if rule is None:
        raise ValueError("装药数量无效。")

    max_distance = rule["max_distance"]
    if distance_km <= 0 or distance_km > max_distance:
        raise ValueError(
            f"装药不足。"
        )

    return rule["slope"] * distance_km


class FireControlApp:
    """封装图形界面与交互逻辑。"""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("铁巢自动化火控计算机")
        self.root.geometry("300x160")
        self.root.resizable(False, False)

        self.charge_var = tk.StringVar(value="1")
        self.distance_var = tk.StringVar()
        self.result_var = tk.StringVar(value="请输入目标距离并点击计算。")

        self._build_ui()

    def _build_ui(self) -> None:
        """创建界面控件。"""
        main_frame = ttk.Frame(self.root, padding=16)
        main_frame.grid(row=0, column=0, sticky="nsew")

        ttk.Label(main_frame, text="装药数量：").grid(
            row=0, column=0, padx=(0, 8), pady=(0, 12), sticky="w"
        )
        charge_box = ttk.Combobox(
            main_frame,
            textvariable=self.charge_var,
            values=[str(number) for number in range(1, 7)],
            state="readonly",
            width=10,
        )
        charge_box.grid(row=0, column=1, pady=(0, 12), sticky="w")

        ttk.Label(main_frame, text="目标距离：").grid(
            row=1, column=0, padx=(0, 8), pady=(0, 12), sticky="w"
        )
        distance_entry = ttk.Entry(
            main_frame,
            textvariable=self.distance_var,
            width=18,
        )
        distance_entry.grid(row=1, column=1, pady=(0, 12), sticky="w")
        ttk.Label(main_frame, text="km").grid(
            row=1, column=2, padx=(8, 0), pady=(0, 12), sticky="w"
        )

        calculate_button = ttk.Button(
            main_frame,
            text="计算",
            command=self.calculate_result,
        )
        calculate_button.grid(row=2, column=0, columnspan=3, pady=(0, 12), sticky="ew")

        result_label = ttk.Label(
            main_frame,
            textvariable=self.result_var,
            justify="left",
            wraplength=320,
        )
        result_label.grid(row=3, column=0, columnspan=3, sticky="w")

        distance_entry.focus_set()

    def calculate_result(self) -> None:
        """处理用户输入并刷新结果。"""
        distance_text = self.distance_var.get().strip()
        if not distance_text:
            self.result_var.set("请输入射程。")
            return

        try:
            charge_count = int(self.charge_var.get())
            distance_km = float(distance_text)
            elevation = calculate_elevation(charge_count, distance_km)
        except ValueError as error:
            self.result_var.set(str(error))
            return

        self.result_var.set(
            f"射程：{distance_km:.2f} km，仰角：{elevation:.2f}°"
        )


def main() -> None:
    """启动图形界面程序。"""
    root = tk.Tk()
    FireControlApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
