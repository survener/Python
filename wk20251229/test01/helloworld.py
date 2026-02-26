import tkinter as tk
import math
import time


class CircularClock:
    def __init__(self, root):
        self.root = root
        self.root.title("Circular Clock")
        self.root.resizable(False, False)

        self.size = 720
        self.center = self.size // 2
        self.radius = 340

        self.canvas = tk.Canvas(
            root,
            width=self.size,
            height=self.size,
            bg="#1e1e1e",
            highlightthickness=0
        )
        self.canvas.pack()

        self.draw_clock_face()
        self.update_clock()

    def draw_clock_face(self):
        # 外圆
        self.canvas.create_oval(
            self.center - self.radius,
            self.center - self.radius,
            self.center + self.radius,
            self.center + self.radius,
            outline="#aaaaaa",
            width=3
        )

        # 刻度
        for i in range(60):
            angle = math.radians(i * 6)
            inner = self.radius - (15 if i % 5 == 0 else 7)
            outer = self.radius

            x1 = self.center + inner * math.sin(angle)
            y1 = self.center - inner * math.cos(angle)
            x2 = self.center + outer * math.sin(angle)
            y2 = self.center - outer * math.cos(angle)

            self.canvas.create_line(
                x1, y1, x2, y2,
                fill="#dddddd" if i % 5 == 0 else "#777777",
                width=2 if i % 5 == 0 else 1
            )

    def draw_hand(self, angle, length, width, color):
        x = self.center + length * math.sin(angle)
        y = self.center - length * math.cos(angle)
        return self.canvas.create_line(
            self.center,
            self.center,
            x,
            y,
            width=width,
            fill=color,
            capstyle=tk.ROUND
        )

    def update_clock(self):
        self.canvas.delete("hands")

        now = time.localtime()
        sec = now.tm_sec
        minute = now.tm_min
        hour = now.tm_hour % 12

        sec_angle = math.radians(sec * 6)
        min_angle = math.radians(minute * 6 + sec * 0.1)
        hour_angle = math.radians(hour * 30 + minute * 0.5)

        self.canvas.addtag_withtag(
            "hands",
            self.draw_hand(hour_angle, 170, 6, "#ffffff")
        )
        self.canvas.addtag_withtag(
            "hands",
            self.draw_hand(min_angle, 200, 4, "#cccccc")
        )
        self.canvas.addtag_withtag(
            "hands",
            self.draw_hand(sec_angle, 320, 2, "#ff5555")
        )

        # 中心点
        self.canvas.create_oval(
            self.center - 5,
            self.center - 5,
            self.center + 5,
            self.center + 5,
            fill="#ff5555",
            outline="",
            tags="hands"
        )

        self.root.after(1000, self.update_clock)


if __name__ == "__main__":
    root = tk.Tk()
    CircularClock(root)
    root.mainloop()
