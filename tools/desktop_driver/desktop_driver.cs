// Safe OS-level Desktop Vision & Input Driver for Hands-On Game Research
// Uses standard Windows GDI CopyFromScreen + Win32 SendInput (hardware scan codes).
// NEVER opens, reads, writes, or injects into target process memory.
// Kill switch: press F12 at any time to abort an input action immediately.

using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.Drawing;
using System.Drawing.Imaging;
using System.IO;
using System.Runtime.InteropServices;
using System.Threading;

class DesktopDriver {
    [DllImport("user32.dll")] static extern bool SetProcessDPIAware();
    [DllImport("user32.dll")] static extern bool GetWindowRect(IntPtr hWnd, out RECT lpRect);
    [DllImport("user32.dll")] static extern bool GetClientRect(IntPtr hWnd, out RECT lpRect);
    [DllImport("user32.dll")] static extern bool ClientToScreen(IntPtr hWnd, ref POINT lpPoint);
    [DllImport("user32.dll")] static extern bool SetForegroundWindow(IntPtr hWnd);
    [DllImport("user32.dll")] static extern bool ShowWindow(IntPtr hWnd, int nCmdShow);
    [DllImport("user32.dll")] static extern bool IsIconic(IntPtr hWnd);
    [DllImport("user32.dll")] static extern IntPtr GetForegroundWindow();
    [DllImport("user32.dll")] static extern uint GetWindowThreadProcessId(IntPtr hWnd, out uint lpdwProcessId);
    [DllImport("kernel32.dll")] static extern uint GetCurrentThreadId();
    [DllImport("user32.dll")] static extern bool AttachThreadInput(uint idAttach, uint idAttachTo, bool fAttach);
    [DllImport("user32.dll")] static extern bool SetCursorPos(int X, int Y);
    [DllImport("user32.dll")] static extern short GetAsyncKeyState(int vKey);
    [DllImport("user32.dll")] static extern int GetSystemMetrics(int nIndex);
    [DllImport("user32.dll", SetLastError = true)] static extern uint SendInput(uint nInputs, INPUT[] pInputs, int cbSize);

    const int SW_RESTORE = 9;
    const int VK_F12 = 0x7B;
    const int SM_CXSCREEN = 0;
    const int SM_CYSCREEN = 1;

    const uint INPUT_MOUSE = 0;
    const uint INPUT_KEYBOARD = 1;
    const uint KEYEVENTF_EXTENDEDKEY = 0x0001;
    const uint KEYEVENTF_KEYUP = 0x0002;
    const uint KEYEVENTF_SCANCODE = 0x0008;

    const uint MOUSEEVENTF_MOVE = 0x0001;
    const uint MOUSEEVENTF_LEFTDOWN = 0x0002;
    const uint MOUSEEVENTF_LEFTUP = 0x0004;
    const uint MOUSEEVENTF_RIGHTDOWN = 0x0008;
    const uint MOUSEEVENTF_RIGHTUP = 0x0010;
    const uint MOUSEEVENTF_WHEEL = 0x0800;
    const uint MOUSEEVENTF_ABSOLUTE = 0x8000;

    [StructLayout(LayoutKind.Sequential)] struct RECT { public int Left, Top, Right, Bottom; }
    [StructLayout(LayoutKind.Sequential)] struct POINT { public int X, Y; }

    [StructLayout(LayoutKind.Sequential)]
    struct INPUT {
        public uint type;
        public InputUnion u;
    }

    [StructLayout(LayoutKind.Explicit)]
    struct InputUnion {
        [FieldOffset(0)] public MOUSEINPUT mi;
        [FieldOffset(0)] public KEYBDINPUT ki;
        [FieldOffset(0)] public HARDWAREINPUT hi;
    }

    [StructLayout(LayoutKind.Sequential)]
    struct MOUSEINPUT {
        public int dx, dy;
        public uint mouseData, dwFlags, time;
        public IntPtr dwExtraInfo;
    }

    [StructLayout(LayoutKind.Sequential)]
    struct KEYBDINPUT {
        public ushort wVk, wScan;
        public uint dwFlags, time;
        public IntPtr dwExtraInfo;
    }

    [StructLayout(LayoutKind.Sequential)]
    struct HARDWAREINPUT {
        public uint uMsg;
        public ushort wParamL, wParamH;
    }

    struct KeyInfo {
        public ushort scan;
        public bool ext;
        public KeyInfo(ushort s, bool e = false) { scan = s; ext = e; }
    }

    static readonly Dictionary<string, KeyInfo> Keys = new Dictionary<string, KeyInfo>(StringComparer.OrdinalIgnoreCase) {
        {"esc", new KeyInfo(0x01)}, {"1", new KeyInfo(0x02)}, {"2", new KeyInfo(0x03)}, {"3", new KeyInfo(0x04)},
        {"4", new KeyInfo(0x05)}, {"5", new KeyInfo(0x06)}, {"6", new KeyInfo(0x07)}, {"7", new KeyInfo(0x08)},
        {"8", new KeyInfo(0x09)}, {"9", new KeyInfo(0x0A)}, {"0", new KeyInfo(0x0B)}, {"tab", new KeyInfo(0x0F)},
        {"q", new KeyInfo(0x10)}, {"w", new KeyInfo(0x11)}, {"e", new KeyInfo(0x12)}, {"r", new KeyInfo(0x13)},
        {"t", new KeyInfo(0x14)}, {"y", new KeyInfo(0x15)}, {"u", new KeyInfo(0x16)}, {"i", new KeyInfo(0x17)},
        {"o", new KeyInfo(0x18)}, {"p", new KeyInfo(0x19)}, {"enter", new KeyInfo(0x1C)}, {"ctrl", new KeyInfo(0x1D)},
        {"a", new KeyInfo(0x1E)}, {"s", new KeyInfo(0x1F)}, {"d", new KeyInfo(0x20)}, {"f", new KeyInfo(0x21)},
        {"g", new KeyInfo(0x22)}, {"h", new KeyInfo(0x23)}, {"j", new KeyInfo(0x24)}, {"k", new KeyInfo(0x25)},
        {"l", new KeyInfo(0x26)}, {"shift", new KeyInfo(0x2A)}, {"z", new KeyInfo(0x2C)}, {"x", new KeyInfo(0x2D)},
        {"c", new KeyInfo(0x2E)}, {"v", new KeyInfo(0x2F)}, {"b", new KeyInfo(0x30)}, {"n", new KeyInfo(0x31)},
        {"m", new KeyInfo(0x32)}, {"space", new KeyInfo(0x39)}, {"f9", new KeyInfo(0x43)},
        {"up", new KeyInfo(0x48, true)}, {"left", new KeyInfo(0x4B, true)},
        {"right", new KeyInfo(0x4D, true)}, {"down", new KeyInfo(0x50, true)},
        {"comma", new KeyInfo(0x33)}, {"period", new KeyInfo(0x34)}, {"slash", new KeyInfo(0x35)},
        {"backspace", new KeyInfo(0x0E)}
    };

    static bool KillSwitchPressed() {
        return (GetAsyncKeyState(VK_F12) & 0x8000) != 0;
    }

    static IntPtr FindRobloxWindow() {
        foreach (var proc in Process.GetProcessesByName("RobloxPlayerBeta")) {
            if (proc.MainWindowHandle != IntPtr.Zero) return proc.MainWindowHandle;
        }
        return IntPtr.Zero;
    }

    static bool FocusWindow(IntPtr hwnd) {
        if (hwnd == IntPtr.Zero) return false;
        if (IsIconic(hwnd)) ShowWindow(hwnd, SW_RESTORE);
        IntPtr fg = GetForegroundWindow();
        if (fg == hwnd) return true;
        uint fgPid, targetPid;
        uint fgTid = GetWindowThreadProcessId(fg, out fgPid);
        uint curTid = GetCurrentThreadId();
        uint targetTid = GetWindowThreadProcessId(hwnd, out targetPid);
        if (fgTid != curTid) AttachThreadInput(curTid, fgTid, true);
        if (targetTid != curTid) AttachThreadInput(curTid, targetTid, true);
        SetForegroundWindow(hwnd);
        if (targetTid != curTid) AttachThreadInput(curTid, targetTid, false);
        if (fgTid != curTid) AttachThreadInput(curTid, fgTid, false);
        Thread.Sleep(120);
        return GetForegroundWindow() == hwnd;
    }

    static Rectangle GetClientScreenRect(IntPtr hwnd) {
        RECT cr;
        GetClientRect(hwnd, out cr);
        POINT tl = new POINT { X = cr.Left, Y = cr.Top };
        ClientToScreen(hwnd, ref tl);
        int w = Math.Max(1, cr.Right - cr.Left);
        int h = Math.Max(1, cr.Bottom - cr.Top);
        return new Rectangle(tl.X, tl.Y, w, h);
    }

    static void SendKey(string name, bool down) {
        KeyInfo ki;
        if (!Keys.TryGetValue(name, out ki)) {
            Console.Error.WriteLine("Unknown key: " + name);
            return;
        }
        uint flags = KEYEVENTF_SCANCODE | (ki.ext ? KEYEVENTF_EXTENDEDKEY : 0) | (down ? 0 : KEYEVENTF_KEYUP);
        var inp = new INPUT[] {
            new INPUT {
                type = INPUT_KEYBOARD,
                u = new InputUnion { ki = new KEYBDINPUT { wVk = 0, wScan = ki.scan, dwFlags = flags } }
            }
        };
        SendInput(1, inp, Marshal.SizeOf(typeof(INPUT)));
    }

    static void MoveMouseAbsolute(int screenX, int screenY) {
        int sw = Math.Max(1, GetSystemMetrics(SM_CXSCREEN));
        int sh = Math.Max(1, GetSystemMetrics(SM_CYSCREEN));
        int ax = (int)Math.Round(screenX * 65535.0 / (sw - 1));
        int ay = (int)Math.Round(screenY * 65535.0 / (sh - 1));
        SetCursorPos(screenX, screenY);
        var inp = new INPUT[] {
            new INPUT {
                type = INPUT_MOUSE,
                u = new InputUnion { mi = new MOUSEINPUT { dx = ax, dy = ay, dwFlags = MOUSEEVENTF_MOVE | MOUSEEVENTF_ABSOLUTE } }
            }
        };
        SendInput(1, inp, Marshal.SizeOf(typeof(INPUT)));
        Thread.Sleep(25);
        // Tiny relative nudge so Roblox UI hover state updates cleanly
        var nudge = new INPUT[] {
            new INPUT { type = INPUT_MOUSE, u = new InputUnion { mi = new MOUSEINPUT { dx = 1, dy = 0, dwFlags = MOUSEEVENTF_MOVE } } },
            new INPUT { type = INPUT_MOUSE, u = new InputUnion { mi = new MOUSEINPUT { dx = -1, dy = 0, dwFlags = MOUSEEVENTF_MOVE } } }
        };
        SendInput(2, nudge, Marshal.SizeOf(typeof(INPUT)));
    }

    static void MouseButton(uint flags, uint mouseData = 0) {
        var inp = new INPUT[] {
            new INPUT { type = INPUT_MOUSE, u = new InputUnion { mi = new MOUSEINPUT { dwFlags = flags, mouseData = mouseData } } }
        };
        SendInput(1, inp, Marshal.SizeOf(typeof(INPUT)));
    }

    static void MouseRelMove(int dx, int dy) {
        var inp = new INPUT[] {
            new INPUT { type = INPUT_MOUSE, u = new InputUnion { mi = new MOUSEINPUT { dx = dx, dy = dy, dwFlags = MOUSEEVENTF_MOVE } } }
        };
        SendInput(1, inp, Marshal.SizeOf(typeof(INPUT)));
    }

    static void SleepSafe(int ms) {
        int elapsed = 0;
        while (elapsed < ms) {
            if (KillSwitchPressed()) throw new OperationCanceledException("Kill switch F12 pressed");
            int step = Math.Min(40, ms - elapsed);
            Thread.Sleep(step);
            elapsed += step;
        }
    }

    static void CaptureRect(Rectangle r, string outPath, bool drawGrid) {
        Directory.CreateDirectory(Path.GetDirectoryName(Path.GetFullPath(outPath)));
        using (var bmp = new Bitmap(r.Width, r.Height, PixelFormat.Format24bppRgb)) {
            using (var g = Graphics.FromImage(bmp)) {
                g.CopyFromScreen(r.Left, r.Top, 0, 0, r.Size, CopyPixelOperation.SourceCopy);
                if (drawGrid) {
                    using (var pen = new Pen(Color.FromArgb(95, 255, 255, 0), 1))
                    using (var font = new Font("Consolas", 11, FontStyle.Bold))
                    using (var bg = new SolidBrush(Color.FromArgb(150, 0, 0, 0)))
                    using (var fg = new SolidBrush(Color.Yellow)) {
                        for (int i = 1; i < 10; i++) {
                            int x = r.Width * i / 10;
                            int y = r.Height * i / 10;
                            g.DrawLine(pen, x, 0, x, r.Height);
                            g.DrawLine(pen, 0, y, r.Width, y);
                            string xl = (i * 100).ToString();
                            string yl = (i * 100).ToString();
                            g.FillRectangle(bg, x + 2, 4, 34, 18);
                            g.DrawString(xl, font, fg, x + 3, 4);
                            g.FillRectangle(bg, 4, y + 2, 34, 18);
                            g.DrawString(yl, font, fg, 5, y + 2);
                        }
                    }
                }
            }
            // Resize slightly if huge (>1600w) to keep vision fast and crisp
            if (bmp.Width > 1440) {
                int nw = 1440;
                int nh = (int)Math.Round(bmp.Height * (1440.0 / bmp.Width));
                using (var resized = new Bitmap(nw, nh)) {
                    using (var g2 = Graphics.FromImage(resized)) {
                        g2.InterpolationMode = System.Drawing.Drawing2D.InterpolationMode.HighQualityBicubic;
                        g2.DrawImage(bmp, 0, 0, nw, nh);
                    }
                    resized.Save(outPath, ImageFormat.Jpeg);
                }
            } else {
                bmp.Save(outPath, ImageFormat.Jpeg);
            }
        }
    }

    // Usage:
    //   info
    //   focus
    //   snap <out.jpg> [grid]
    //   click <nx0_1000> <ny0_1000> [left|right|double]
    //   orbit <dx_pixels> <dy_pixels> [steps]
    //   scroll <notches_signed>
    //   hold <key1+key2> <ms>
    //   tap <key> [count] [gap_ms]
    //   seq "<cmd1>;<cmd2>;..."
    static bool EnsureForeground(IntPtr hwnd) {
        if (GetForegroundWindow() == hwnd) return true;
        return FocusWindow(hwnd);
    }

    static void RunSingle(IntPtr hwnd, Rectangle r, string[] parts) {
        if (parts.Length == 0) return;
        string cmd = parts[0].ToLowerInvariant();
        if (cmd != "wait" && !EnsureForeground(hwnd)) {
            Console.Error.WriteLine("SKIP_NOT_FOREGROUND");
            return;
        }
        if (cmd == "wait") {
            SleepSafe(int.Parse(parts[1]));
        } else if (cmd == "click") {
            double nx = double.Parse(parts[1]) / 1000.0;
            double ny = double.Parse(parts[2]) / 1000.0;
            string mode = parts.Length > 3 ? parts[3].ToLowerInvariant() : "left";
            int sx = r.Left + (int)Math.Round(nx * r.Width);
            int sy = r.Top + (int)Math.Round(ny * r.Height);
            MoveMouseAbsolute(sx, sy);
            SleepSafe(60);
            if (mode == "right") {
                MouseButton(MOUSEEVENTF_RIGHTDOWN); SleepSafe(55); MouseButton(MOUSEEVENTF_RIGHTUP);
            } else if (mode == "double") {
                MouseButton(MOUSEEVENTF_LEFTDOWN); SleepSafe(45); MouseButton(MOUSEEVENTF_LEFTUP);
                SleepSafe(70);
                MouseButton(MOUSEEVENTF_LEFTDOWN); SleepSafe(45); MouseButton(MOUSEEVENTF_LEFTUP);
            } else {
                MouseButton(MOUSEEVENTF_LEFTDOWN); SleepSafe(55); MouseButton(MOUSEEVENTF_LEFTUP);
            }
            Console.WriteLine("CLICKED (" + parts[1] + "," + parts[2] + ") -> screen (" + sx + "," + sy + ") " + mode);
        } else if (cmd == "hover") {
            double nx = double.Parse(parts[1]) / 1000.0;
            double ny = double.Parse(parts[2]) / 1000.0;
            int sx = r.Left + (int)Math.Round(nx * r.Width);
            int sy = r.Top + (int)Math.Round(ny * r.Height);
            MoveMouseAbsolute(sx, sy);
        } else if (cmd == "orbit") {
            int dx = int.Parse(parts[1]);
            int dy = int.Parse(parts[2]);
            int steps = parts.Length > 3 ? int.Parse(parts[3]) : 16;
            int cx = r.Left + r.Width / 2;
            int cy = r.Top + r.Height / 2;
            MoveMouseAbsolute(cx, cy);
            SleepSafe(40);
            MouseButton(MOUSEEVENTF_RIGHTDOWN);
            SleepSafe(40);
            int movedX = 0, movedY = 0;
            for (int i = 1; i <= steps; i++) {
                int tx = dx * i / steps;
                int ty = dy * i / steps;
                MouseRelMove(tx - movedX, ty - movedY);
                movedX = tx; movedY = ty;
                SleepSafe(18);
            }
            MouseButton(MOUSEEVENTF_RIGHTUP);
            Console.WriteLine("ORBIT dx=" + dx + " dy=" + dy);
        } else if (cmd == "scroll") {
            int notches = int.Parse(parts[1]);
            int cx = r.Left + r.Width / 2;
            int cy = r.Top + r.Height / 2;
            MoveMouseAbsolute(cx, cy);
            int count = Math.Abs(notches);
            uint delta = unchecked((uint)(notches > 0 ? 120 : -120));
            for (int i = 0; i < count; i++) {
                MouseButton(MOUSEEVENTF_WHEEL, delta);
                SleepSafe(35);
            }
            Console.WriteLine("SCROLLED " + notches);
        } else if (cmd == "hold") {
            string[] combo = parts[1].Split('+');
            int ms = int.Parse(parts[2]);
            try {
                foreach (var k in combo) SendKey(k, true);
                SleepSafe(ms);
            } finally {
                foreach (var k in combo) SendKey(k, false);
            }
            Console.WriteLine("HELD " + parts[1] + " for " + ms + "ms");
        } else if (cmd == "tap") {
            string key = parts[1];
            int count = parts.Length > 2 ? int.Parse(parts[2]) : 1;
            int gap = parts.Length > 3 ? int.Parse(parts[3]) : 120;
            for (int i = 0; i < count; i++) {
                SendKey(key, true); SleepSafe(65); SendKey(key, false);
                if (i + 1 < count) SleepSafe(gap);
            }
            Console.WriteLine("TAPPED " + key + " x" + count);
        } else if (cmd == "snap") {
            bool grid = parts.Length > 2 && parts[2].Equals("grid", StringComparison.OrdinalIgnoreCase);
            CaptureRect(r, parts[1], grid);
            Console.WriteLine("SNAPPED " + parts[1] + " (" + r.Width + "x" + r.Height + ")");
        }
    }

    static int Main(string[] args) {
        SetProcessDPIAware();
        if (args.Length == 0) {
            Console.WriteLine("Usage: desktop_driver <info|focus|snap|click|orbit|scroll|hold|tap|seq> ...");
            return 1;
        }
        IntPtr hwnd = FindRobloxWindow();
        if (hwnd == IntPtr.Zero) {
            Console.Error.WriteLine("NO_ROBLOX_WINDOW");
            return 2;
        }
        string cmd = args[0].ToLowerInvariant();
        if (cmd == "info") {
            var r = GetClientScreenRect(hwnd);
            Console.WriteLine("HWND=" + hwnd + " RECT=" + r.Left + "," + r.Top + "," + r.Width + "x" + r.Height + " FG=" + (GetForegroundWindow() == hwnd));
            return 0;
        }
        FocusWindow(hwnd);
        var rect = GetClientScreenRect(hwnd);
        if (cmd == "focus") {
            Console.WriteLine("FOCUSED RECT=" + rect.Left + "," + rect.Top + "," + rect.Width + "x" + rect.Height);
            return 0;
        }
        try {
            if (cmd == "seq") {
                string[] steps = args[1].Split(new[] { ';' }, StringSplitOptions.RemoveEmptyEntries);
                foreach (var s in steps) {
                    var parts = s.Trim().Split(new[] { ' ' }, StringSplitOptions.RemoveEmptyEntries);
                    RunSingle(hwnd, rect, parts);
                }
            } else {
                RunSingle(hwnd, rect, args);
            }
        } catch (OperationCanceledException ex) {
            Console.Error.WriteLine("ABORTED: " + ex.Message);
            return 3;
        }
        return 0;
    }
}
