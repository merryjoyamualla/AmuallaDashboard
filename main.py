import customtkinter as ctk
from tkinter import messagebox
import socket
import platform
import psutil
from datetime import datetime
from tkinter import filedialog, messagebox
import time
import subprocess
import threading
import re
import platform
import getpass
import ctypes
import os
import tempfile


# AMUALLA DASHBOARD — MODULE 1: RESOURCE MONITOR

ctk.set_appearance_mode('dark')

ctk.set_default_color_theme('blue')



BG = '#07111F'

CARD = '#0D1B2D'

BORDER = '#263B55'

MUTED = '#9DB4D0'

BLUE = '#60A5FA'

GREEN = '#22C55E'

AMBER = '#F59E0B'

RED = '#EF4444'



app = ctk.CTk()

app.title('SysToolkit - Administrator Toolkit')

app.geometry('1360x840')

app.minsize(1100, 680)

app.configure(fg_color=BG)




# LEFT SIDEBAR
sidebar = ctk.CTkFrame(
    app,
    width=205,
    corner_radius=0,
    fg_color="#101E30"
)

sidebar.pack(
    side="left",
    fill="y",
    padx=(0, 10),
    pady=0
)

sidebar.pack_propagate(False)


ctk.CTkLabel(sidebar, text='SysAdmin', font=('Arial', 25, 'bold')).pack(pady=(32, 5))

ctk.CTkLabel(sidebar, text='Admin Toolkit', text_color=MUTED).pack(pady=(0, 38))

# Navigation commands resolve when a button is clicked, after all pages exist.

for label, page in [

    ('⌂  Dashboard', 'dashboard'),

    ('▣  Resource Monitor', 'resource'),

    ('⌘  Network Tools', 'network'),

    ('⚙  Security and Maintenance', 'security'),
]:

    ctk.CTkButton(

        sidebar, text=label, font=('Arial', 14, 'bold'), height=44,

        corner_radius=10, anchor='w',

        command=lambda destination=page: show_page(destination)

    ).pack(fill='x', padx=12, pady=7)

    # =====================================
# DASHBOARD PAGE
# =====================================

dashboard_page = ctk.CTkScrollableFrame(
    app,
    fg_color="transparent",
    corner_radius=0,
    scrollbar_button_color="#2563EB",
    scrollbar_button_hover_color="#1D4ED8"
) 
home_header = ctk.CTkFrame(dashboard_page, fg_color="transparent")
home_header.pack(fill="x", padx=12, pady=(16, 18))
ctk.CTkLabel(home_header, text="Dashboard Overview",
             font=("Arial", 29, "bold")).pack(anchor="w")
ctk.CTkLabel(home_header, text="System & Network Administrator Toolkit  •  Live overview",
             font=("Arial", 14), text_color=MUTED).pack(anchor="w", pady=(4, 0))

device_card = ctk.CTkFrame(dashboard_page, fg_color=CARD, corner_radius=14,
                           border_width=1, border_color=BORDER)
device_card.pack(fill="x", padx=12, pady=(0, 15))
ctk.CTkLabel(device_card, text="DEVICE INFORMATION",
             font=("Arial", 17, "bold")).pack(anchor="w", padx=20, pady=(16, 10))
device_grid = ctk.CTkFrame(device_card, fg_color="transparent")
device_grid.pack(fill="x", padx=20, pady=(0, 18))
for column in range(2):
    device_grid.grid_columnconfigure(column, weight=1)

def home_detail(row, column, heading, initial):
    box = ctk.CTkFrame(device_grid, fg_color="transparent")
    box.grid(row=row, column=column, sticky="ew", padx=6, pady=7)
    ctk.CTkLabel(box, text=heading, font=("Arial", 12),
                 text_color=MUTED).pack(anchor="w")
    label = ctk.CTkLabel(box, text=initial, font=("Arial", 15, "bold"))
    label.pack(anchor="w", pady=(3, 0))
    return label

home_host = home_detail(0, 0, "DEVICE NAME", "Loading...")
home_os = home_detail(0, 1, "OPERATING SYSTEM", "Loading...")
home_uptime = home_detail(1, 0, "SYSTEM UPTIME", "Loading...")
home_health = home_detail(1, 1, "DEVICE HEALTH", "Checking...")

home_metrics = ctk.CTkFrame(dashboard_page, fg_color="transparent")
home_metrics.pack(fill="x", padx=7, pady=(0, 15))
for column in range(3):
    home_metrics.grid_columnconfigure(column, weight=1, uniform="home_metrics")

def home_metric(column, heading, accent):
    frame = ctk.CTkFrame(home_metrics, fg_color=CARD, corner_radius=14,
                         border_width=1, border_color=BORDER)
    frame.grid(row=0, column=column, sticky="nsew", padx=5)
    ctk.CTkLabel(frame, text=heading, font=("Arial", 13, "bold"),
                 text_color=accent).pack(anchor="w", padx=15, pady=(17, 8))
    value = ctk.CTkLabel(frame, text="--%", font=("Arial", 26, "bold"))
    value.pack(anchor="w", padx=15)
    progress = ctk.CTkProgressBar(frame, height=9, progress_color=accent,
                                  fg_color="#263B55")
    progress.pack(fill="x", padx=15, pady=(10, 9))
    progress.set(0)
    detail = ctk.CTkLabel(frame, text="Loading...", font=("Arial", 11),
                          text_color=MUTED, anchor="w")
    detail.pack(fill="x", padx=15, pady=(0, 17))
    return value, progress, detail

home_cpu = home_metric(0, "CPU USAGE", "#60A5FA")
home_ram = home_metric(1, "MEMORY USAGE", "#A78BFA")
home_disk = home_metric(2, "DISK USAGE", "#34D399")

home_bottom = ctk.CTkFrame(dashboard_page, fg_color=CARD, corner_radius=14,
                           border_width=1, border_color=BORDER)
home_bottom.pack(fill="x", padx=12, pady=(0, 15))
ctk.CTkLabel(home_bottom, text="QUICK ACCESS", font=("Arial", 17, "bold")
             ).pack(anchor="w", padx=20, pady=(16, 5))
ctk.CTkLabel(home_bottom, text="Open a module to see detailed information and tools.",
             font=("Arial", 12), text_color=MUTED).pack(anchor="w", padx=20)
home_actions = ctk.CTkFrame(home_bottom, fg_color="transparent")
home_actions.pack(fill="x", padx=15, pady=(12, 18))
for text, destination in [
    ("Resource Monitor", "resource"),
    ("Network Tools", "network"),
    ("Security & Maintenance", "security"),
]:
    ctk.CTkButton(home_actions, text=text, height=40, corner_radius=9,
                  command=lambda page=destination: show_page(page)
                  ).pack(side="left", expand=True, fill="x", padx=5)

def refresh_home_dashboard():
    try:
        home_host.configure(text=socket.gethostname())
        home_os.configure(text=f"{platform.system()} {platform.release()}")
        elapsed = max(0, int(time.time() - psutil.boot_time()))
        days, remaining = divmod(elapsed, 86400)
        hours, remaining = divmod(remaining, 3600)
        minutes = remaining // 60
        home_uptime.configure(text=f"{days}d {hours}h {minutes}m")
        cpu = psutil.cpu_percent(interval=None)
        memory = psutil.virtual_memory()
        disk = psutil.disk_usage("C:\\")
        for widgets, usage, description in [
            (home_cpu, cpu, f"{psutil.cpu_count(logical=True)} logical cores"),
            (home_ram, memory.percent, f"{memory.used / (1024**3):.1f} / {memory.total / (1024**3):.1f} GB"),
            (home_disk, disk.percent, f"{disk.free / (1024**3):.1f} GB free"),
        ]:
            value, bar, detail = widgets
            value.configure(text=f"{usage:.1f}%")
            bar.set(max(0, min(1, usage / 100)))
            detail.configure(text=description)
        if max(cpu, memory.percent, disk.percent) >= 90:
            home_health.configure(text="Critical", text_color=RED)
        elif max(cpu, memory.percent, disk.percent) >= 75:
            home_health.configure(text="Warning", text_color=AMBER)
        else:
            home_health.configure(text="Normal", text_color=GREEN)
    except Exception:
        home_health.configure(text="Unavailable", text_color=MUTED)
    app.after(3000, refresh_home_dashboard)


# =====================================
# DASHBOARD OVERVIEW - NEW DESIGN
# =====================================

import tkinter as tk

DASH_CARD = "#0E2239"
DASH_BORDER = "#1A3B5B"
DASH_TEXT = "#EAF2FF"
DASH_MUTED = "#9DBCE5"

dashboard_page = ctk.CTkScrollableFrame(
    app,
    fg_color="transparent",
    corner_radius=0,
    scrollbar_button_color="#2563EB",
    scrollbar_button_hover_color="#1D4ED8"
)

# HEADER
home_header = ctk.CTkFrame(
    dashboard_page, fg_color="transparent"
)
home_header.pack(fill="x", padx=12, pady=(8, 20))

header_left = ctk.CTkFrame(home_header, fg_color="transparent")
header_left.pack(side="left", fill="x", expand=True)

ctk.CTkLabel(
    header_left,
    text="Dashboard Overview",
    font=("Arial", 30, "bold"),
    text_color=DASH_TEXT
).pack(anchor="w")

ctk.CTkLabel(
    header_left,
    text="System status and basic information about your computer",
    font=("Arial", 15),
    text_color=DASH_MUTED
).pack(anchor="w", pady=(5, 0))

date_card = ctk.CTkFrame(
    home_header,
    fg_color=DASH_CARD,
    corner_radius=14,
    border_width=1,
    border_color=DASH_BORDER
)
date_card.pack(side="right", padx=(15, 0))

home_date = ctk.CTkLabel(
    date_card, text="Loading date...",
    font=("Arial", 14, "bold"),
    text_color=DASH_MUTED
)
home_date.pack(padx=24, pady=(13, 3))

home_clock = ctk.CTkLabel(
    date_card, text="Loading time...",
    font=("Arial", 12),
    text_color=BLUE
)
home_clock.pack(pady=(0, 13))


# DEVICE INFORMATION
device_card = ctk.CTkFrame(
    dashboard_page,
    fg_color=DASH_CARD,
    corner_radius=16,
    border_width=1,
    border_color=DASH_BORDER
)
device_card.pack(fill="x", padx=12, pady=(0, 20))

ctk.CTkLabel(
    device_card,
    text="▣  Device Information",
    font=("Arial", 19, "bold"),
    text_color=DASH_TEXT
).pack(anchor="w", padx=22, pady=(18, 15))

device_grid = ctk.CTkFrame(
    device_card, fg_color="transparent"
)
device_grid.pack(fill="x", padx=18, pady=(0, 22))

for col in range(4):
    device_grid.grid_columnconfigure(
        col, weight=1, uniform="device"
    )

def home_detail(column, icon, heading):
    item = ctk.CTkFrame(
        device_grid, fg_color="transparent"
    )
    item.grid(
        row=0, column=column,
        sticky="nsew", padx=8, pady=5
    )

    ctk.CTkLabel(
        item, text=icon,
        font=("Arial", 24, "bold"),
        text_color="#159FFF"
    ).pack(pady=(0, 5))

    ctk.CTkLabel(
        item, text=heading,
        font=("Arial", 12),
        text_color=DASH_MUTED
    ).pack()

    value = ctk.CTkLabel(
        item, text="Loading...",
        font=("Arial", 13, "bold"),
        text_color=DASH_TEXT
    )
    value.pack(pady=(5, 0))

    return value

home_host = home_detail(0, "▣", "Hostname")
home_os = home_detail(1, "⊞", "Operating System")
home_uptime = home_detail(2, "◷", "System Uptime")
home_health = home_detail(3, "✓", "Device Health")


# CPU, MEMORY AND DISK CARDS
home_metrics = ctk.CTkFrame(
    dashboard_page, fg_color="transparent"
)
home_metrics.pack(fill="x", padx=6, pady=(0, 20))

for col in range(3):
    home_metrics.grid_columnconfigure(
        col, weight=1, uniform="metrics"
    )

def home_metric(column, icon, heading, subtitle, accent):
    card = ctk.CTkFrame(
        home_metrics,
        fg_color=DASH_CARD,
        corner_radius=16,
        border_width=1,
        border_color=DASH_BORDER
    )
    card.grid(
        row=0, column=column,
        sticky="nsew", padx=6
    )

    ctk.CTkLabel(
        card,
        text=f"{icon}  {heading}",
        font=("Arial", 18, "bold"),
        text_color=DASH_TEXT
    ).pack(anchor="w", padx=20, pady=(20, 3))

    ctk.CTkLabel(
        card, text=subtitle,
        font=("Arial", 13),
        text_color=DASH_MUTED
    ).pack(anchor="w", padx=20)

    circle = tk.Canvas(
        card,
        width=170,
        height=170,
        bg=DASH_CARD,
        highlightthickness=0
    )
    circle.pack(pady=(15, 4))

    circle.create_arc(
        20, 20, 150, 150,
        start=0, extent=359.9,
        style="arc",
        outline="#203E60",
        width=12
    )

    arc = circle.create_arc(
        20, 20, 150, 150,
        start=90, extent=0,
        style="arc",
        outline=accent,
        width=12
    )

    value = circle.create_text(
        85, 85,
        text="--%",
        fill=DASH_TEXT,
        font=("Arial", 27, "bold")
    )

    status = ctk.CTkLabel(
        card,
        text="● Checking",
        font=("Arial", 13, "bold"),
        text_color=GREEN
    )
    status.pack(pady=(0, 5))

    detail = ctk.CTkLabel(
        card,
        text="Loading...",
        font=("Arial", 11),
        text_color=DASH_MUTED
    )
    detail.pack(pady=(0, 18))

    return circle, arc, value, status, detail

home_cpu = home_metric(
    0, "▣", "CPU Usage",
    "Processor Utilization", "#13A8FF"
)

home_ram = home_metric(
    1, "▤", "Memory Usage",
    "RAM Utilization", "#43D88C"
)

home_disk = home_metric(
    2, "◉", "Disk Usage",
    "Storage Utilization", "#FF9F2E"
)


# QUICK ACCESS
home_bottom = ctk.CTkFrame(
    dashboard_page,
    fg_color=DASH_CARD,
    corner_radius=16,
    border_width=1,
    border_color=DASH_BORDER
)
home_bottom.pack(fill="x", padx=12, pady=(0, 20))

ctk.CTkLabel(
    home_bottom,
    text="⚡  Quick Access",
    font=("Arial", 19, "bold"),
    text_color=DASH_TEXT
).pack(anchor="w", padx=22, pady=(18, 3))

ctk.CTkLabel(
    home_bottom,
    text="Common system management tasks",
    font=("Arial", 13),
    text_color=DASH_MUTED
).pack(anchor="w", padx=22)

home_actions = ctk.CTkFrame(
    home_bottom, fg_color="transparent"
)
home_actions.pack(fill="x", padx=15, pady=(15, 20))

for col in range(3):
    home_actions.grid_columnconfigure(
        col, weight=1, uniform="actions"
    )

quick_actions = [
    ("▣  Resource Monitor", "resource", "#493A83"),
    ("⌘  Network Tools", "network", "#174582"),
    ("⬡  Security Tools", "security", "#176052")
]

for index, (label, destination, color) in enumerate(quick_actions):
    ctk.CTkButton(
        home_actions,
        text=label,
        font=("Arial", 14, "bold"),
        height=65,
        corner_radius=13,
        fg_color=color,
        hover_color="#285B92",
        command=lambda page=destination: show_page(page)
    ).grid(
        row=0, column=index,
        sticky="ew", padx=6
    )


# LIVE DASHBOARD UPDATES
def update_home_circle(widgets, percentage, description):
    canvas, arc, value, status, detail = widgets

    percentage = max(0, min(100, float(percentage)))

    canvas.itemconfigure(
        arc, extent=-(percentage / 100) * 359.9
    )
    canvas.itemconfigure(
        value, text=f"{percentage:.0f}%"
    )

    if percentage >= 90:
        status.configure(
            text="● Critical", text_color=RED
        )
    elif percentage >= 75:
        status.configure(
            text="● Warning", text_color=AMBER
        )
    else:
        status.configure(
            text="● Normal", text_color=GREEN
        )

    detail.configure(text=description)


def refresh_home_dashboard():
    now = datetime.now()

    home_date.configure(
        text=now.strftime("%B %d, %Y")
    )
    home_clock.configure(
        text=now.strftime("%A, %I:%M %p")
    )

    try:
        home_host.configure(
            text=socket.gethostname()
        )

        home_os.configure(
            text=f"{platform.system()} {platform.release()}"
        )

        elapsed = max(
            0, int(time.time() - psutil.boot_time())
        )
        days, remaining = divmod(elapsed, 86400)
        hours = remaining // 3600

        home_uptime.configure(
            text=f"{days} days, {hours} hours"
        )

        cpu = psutil.cpu_percent(interval=None)
        memory = psutil.virtual_memory()
        disk = psutil.disk_usage("C:\\")

        update_home_circle(
            home_cpu,
            cpu,
            f"{psutil.cpu_count(logical=True)} logical cores"
        )

        update_home_circle(
            home_ram,
            memory.percent,
            f"{memory.used / 1024**3:.1f} / "
            f"{memory.total / 1024**3:.1f} GB"
        )

        update_home_circle(
            home_disk,
            disk.percent,
            f"{disk.free / 1024**3:.1f} GB free"
        )

        maximum = max(
            cpu, memory.percent, disk.percent
        )

        if maximum >= 90:
            home_health.configure(
                text="Critical", text_color=RED
            )
        elif maximum >= 75:
            home_health.configure(
                text="Warning", text_color=AMBER
            )
        else:
            home_health.configure(
                text="Good", text_color=GREEN
            )

    except Exception as error:
        home_health.configure(
            text="Unavailable", text_color=MUTED
        )
        print("Dashboard update error:", error)

    app.after(3000, refresh_home_dashboard)


network_page = ctk.CTkScrollableFrame(

    app, fg_color='transparent', corner_radius=0,

    scrollbar_button_color='#2563EB', scrollbar_button_hover_color='#1D4ED8'

)

ctk.CTkLabel(network_page, text='MODULE 2 - NETWORK TOOLS',

             font=('Arial', 25, 'bold')).pack(anchor='w', padx=15, pady=(20, 8))

ctk.CTkLabel(network_page, text='Basic Network Diagnostic Tools',

             font=('Arial', 16), text_color=MUTED).pack(anchor='w', padx=15, pady=(0, 20))



# =====================================

# NETWORK TOOLS CARDS

# =====================================





def toggle_ping():
    toggle_tool(ping_frame, ping_card)


def toggle_ip():
    toggle_tool(ip_frame, ip_card)


def toggle_dns():
    toggle_tool(dns_frame, dns_card)


def toggle_trace():
    toggle_tool(trace_frame, trace_card)


# Two-column layout: the existing detail panels remain unchanged.
network_cards_container = ctk.CTkFrame(network_page, fg_color="transparent")
network_cards_container.pack(fill="x", padx=3, pady=(0, 12))
network_cards_container.grid_columnconfigure(0, weight=1, uniform="network_cards")
network_cards_container.grid_columnconfigure(1, weight=1, uniform="network_cards")

network_positions = {
    "PING TEST": (0, 0),
    "IP CONFIGURATION": (0, 1),
    "DNS LOOKUP": (2, 0),
    "TRACEROUTE": (2, 1),
}


def toggle_tool(frame, card):
    # Keep the original expand/collapse action, only change positioning.
    if frame.winfo_manager() == "grid":
        frame.grid_remove()
    else:
        info = card.grid_info()
        frame.grid(row=int(info["row"]) + 1,
                   column=int(info["column"]),
                   sticky="new", padx=12, pady=(0, 12))


for tool, detail in [

    ("PING TEST", "Check reachability, response time, and packet loss."),

    ("IP CONFIGURATION", "View local IP, subnet, gateway, and DNS servers."),

    ("DNS LOOKUP", "Resolve a domain name to an IP address."),

    ("TRACEROUTE", "Display the network path to a destination."),

]:



    tool_card = ctk.CTkFrame(

        network_cards_container,

        fg_color=CARD,

        corner_radius=12,

        border_width=1,

        border_color=BORDER

    )



    card_row, card_col = network_positions[tool]
    tool_card.grid(row=card_row, column=card_col, sticky="nsew", padx=12, pady=8)



    if tool == "PING TEST":

        ping_card = tool_card



        tool_button = ctk.CTkButton(

            tool_card,

            text="PING TEST  ▼",

            font=("Arial", 16, "bold"),

            anchor="w",

            fg_color="transparent",

            hover_color="#1B3550",

            height=45,

            command=toggle_ping

        )



        tool_button.pack(fill="x", padx=10, pady=(5, 0))



    elif tool == "IP CONFIGURATION":

        ip_card = tool_card



        ip_tool_button = ctk.CTkButton(

            tool_card,

            text="IP CONFIGURATION  ▼",

            font=("Arial", 16, "bold"),

            anchor="w",

            fg_color="transparent",

            hover_color="#1B3550",

            height=45,

            command=toggle_ip

        )



        ip_tool_button.pack(fill="x", padx=10, pady=(5, 0))



    elif tool == "DNS LOOKUP":

        dns_card = tool_card



        dns_tool_button = ctk.CTkButton(

            tool_card,

            text="DNS LOOKUP  ▼",

            font=("Arial", 16, "bold"),

            anchor="w",

            fg_color="transparent",

            hover_color="#1B3550",

            height=45,

            command=toggle_dns

        )



        dns_tool_button.pack(fill="x", padx=10, pady=(5, 0))



    elif tool == "TRACEROUTE":
        trace_card = tool_card
        trace_tool_button = ctk.CTkButton(
            tool_card, text="TRACEROUTE  ▼", font=("Arial", 16, "bold"),
            anchor="w", fg_color="transparent", hover_color="#1B3550",
            height=45, command=toggle_trace
        )
        trace_tool_button.pack(fill="x", padx=10, pady=(5, 0))

    ctk.CTkLabel(

        tool_card,

        text=detail,

        font=("Arial", 13),

        text_color=MUTED

    ).pack(anchor="w", padx=16, pady=(0, 12))





# Module 3 placeholder (initially hidden)


# =====================================
# MODULE 3 - SECURITY AND MAINTENANCE
# STEP 1: PAGE LAYOUT
# =====================================

security_page = ctk.CTkScrollableFrame(
    app,
    fg_color="transparent",
    corner_radius=0,
    scrollbar_button_color="#2563EB",
    scrollbar_button_hover_color="#1D4ED8"
)
# PAGE TITLE
ctk.CTkLabel(
    security_page,
    text="MODULE 3 - SECURITY AND MAINTENANCE",
    font=("Arial", 25, "bold")
).pack(anchor="w", padx=15, pady=(20, 8))

ctk.CTkLabel(
    security_page,
    text="Basic Windows security checks and maintenance tools",
    font=("Arial", 14),
    text_color=MUTED
).pack(anchor="w", padx=15, pady=(0, 20))


# =====================================
# PART A - SECURITY CHECKS
# =====================================

security_check_frame = ctk.CTkFrame(
    security_page,
    fg_color=CARD,
    corner_radius=12,
    border_width=1,
    border_color=BORDER
)

security_check_frame.pack(
    fill="x",
    padx=15,
    pady=10
)

ctk.CTkLabel(
    security_check_frame,
    text="SECURITY CHECK",
    font=("Arial", 19, "bold")
).pack(anchor="w", padx=15, pady=(15, 10))

security_items = [
    "Firewall Status",
    "Antivirus Status",
    "Operating System",
    "Current Logged-in User",
    "Administrator Privilege Status",
    "Windows Update Status",
    "Recent Login Information"
]

security_status_labels = {}

for item in security_items:
    item_label = ctk.CTkLabel(
        security_check_frame,
        text=f"• {item}: Not checked",
        font=("Arial", 14),
        text_color=MUTED,
        anchor="w"
    )

    item_label.pack(
        fill="x",
        padx=20,
        pady=5
    )

    security_status_labels[item] = item_label


# OVERALL SECURITY SUMMARY
security_summary = ctk.CTkLabel(
    security_check_frame,
    text="Overall: Run a security check to view results.",
    font=("Arial", 14, "bold"),
    text_color=BLUE
)

security_summary.pack(
    anchor="w",
    padx=20,
    pady=(15, 15)
)


# =====================================
# STEP 2 - FIREWALL STATUS DETECTION
# =====================================

def check_firewall():
    firewall_label = security_status_labels["Firewall Status"]

    firewall_label.configure(
        text="• Firewall Status: Checking...",
        text_color=MUTED
    )

    try:
        result = subprocess.run(
            [
                "powershell",
                "-NoProfile",
                "-NonInteractive",
                "-Command",
                "Get-NetFirewallProfile | "
                "Select-Object -ExpandProperty Enabled"
            ],
            capture_output=True,
            text=True,
            timeout=15,
            creationflags=subprocess.CREATE_NO_WINDOW
        )

        if result.returncode != 0:
            raise RuntimeError("Firewall check failed")

        values = [
            line.strip().lower()
            for line in result.stdout.splitlines()
            if line.strip()
        ]

        if len(values) != 3:
            raise RuntimeError("Unexpected firewall response")

        if all(value == "true" for value in values):
            firewall_label.configure(
                text="✓ Firewall: Enabled (all profiles)",
                text_color=GREEN
            )

        elif any(value == "false" for value in values):
            firewall_label.configure(
                text="⚠ Firewall: Attention needed (profile disabled)",
                text_color=AMBER
            )

        else:
            raise RuntimeError("Unknown firewall status")

    except (OSError, RuntimeError, subprocess.TimeoutExpired):
        firewall_label.configure(
            text="• Firewall: Status unavailable",
            text_color=MUTED
        )


# =====================================
# FIREWALL BUTTON
# =====================================

firewall_button = ctk.CTkButton(
    security_check_frame,
    text="Check Firewall Status",
    font=("Arial", 14, "bold"),
    height=40,
    fg_color="#2563EB",
    hover_color="#1D4ED8",
    command=check_firewall
)

firewall_button.pack(
    fill="x",
    padx=20,
    pady=(5, 15)
)


# =====================================
# STEP 3 - ANTIVIRUS STATUS DETECTION
# =====================================

def check_antivirus():
    antivirus_label = security_status_labels["Antivirus Status"]

    antivirus_label.configure(
        text="• Antivirus Status: Checking...",
        text_color=MUTED
    )

    try:
        result = subprocess.run(
            [
                "powershell",
                "-NoProfile",
                "-NonInteractive",
                "-Command",
                "Get-CimInstance -Namespace root/SecurityCenter2 "
                "-ClassName AntivirusProduct | "
                "Select-Object -ExpandProperty displayName"
            ],
            capture_output=True,
            text=True,
            timeout=15,
            creationflags=subprocess.CREATE_NO_WINDOW
        )

        if result.returncode != 0:
            raise RuntimeError("Antivirus information unavailable")

        antivirus_names = [
            name.strip()
            for name in result.stdout.splitlines()
            if name.strip()
        ]

        if antivirus_names:
            antivirus_label.configure(
                text="• Antivirus Detected: " + ", ".join(antivirus_names),
                text_color=GREEN
            )
        else:
            antivirus_label.configure(
                text="⚠ Antivirus: No registered product detected",
                text_color=AMBER
            )

    except (OSError, RuntimeError, subprocess.TimeoutExpired):
        antivirus_label.configure(
            text="• Antivirus: Status unavailable",
            text_color=MUTED
        )


# =====================================
# ANTIVIRUS CHECK BUTTON
# =====================================

antivirus_button = ctk.CTkButton(
    security_check_frame,
    text="Check Antivirus Status",
    font=("Arial", 14, "bold"),
    height=40,
    fg_color="#2563EB",
    hover_color="#1D4ED8",
    command=check_antivirus
)

antivirus_button.pack(
    fill="x",
    padx=20,
    pady=(5, 15)
)


# =====================================
# STEP 4 - OS AND LOGGED-IN USER
# =====================================

def check_system_user():

    os_label = security_status_labels["Operating System"]

    user_label = security_status_labels["Current Logged-in User"]

    try:
        os_name = platform.system()
        os_release = platform.release()
        os_version = platform.version()

        os_label.configure(
            text=f"✓ Operating System: {os_name} {os_release} (Build {os_version})",
            text_color=GREEN
        )

    except Exception:
        os_label.configure(
            text="• Operating System: Information unavailable",
            text_color=MUTED
        )

    try:
        username = getpass.getuser()

        user_label.configure(
            text=f"✓ Logged-in User: {username}",
            text_color=GREEN
        )

    except Exception:
        user_label.configure(
            text="• Logged-in User: Information unavailable",
            text_color=MUTED
        )


# =====================================
# OS AND USER INFORMATION BUTTON
# =====================================

system_user_button = ctk.CTkButton(
    security_check_frame,
    text="View OS and User Information",
    font=("Arial", 14, "bold"),
    height=40,
    fg_color="#2563EB",
    hover_color="#1D4ED8",
    command=check_system_user
)

system_user_button.pack(
    fill="x",
    padx=20,
    pady=(5, 15)
)

# =====================================
# STEP 5 - ADMINISTRATOR PRIVILEGE CHECK
# =====================================

def check_admin_privileges():

    admin_label = security_status_labels[
        "Administrator Privilege Status"
    ]

    try:
        is_admin = ctypes.windll.shell32.IsUserAnAdmin()

        if is_admin:
            admin_label.configure(
                text="✓ Administrator: Running with administrator privileges",
                text_color=GREEN
            )

        else:
            admin_label.configure(
                text="• Administrator: Running with standard privileges",
                text_color=BLUE
            )

    except (AttributeError, OSError):
        admin_label.configure(
            text="• Administrator: Status unavailable",
            text_color=MUTED
        )


# =====================================
# ADMINISTRATOR CHECK BUTTON
# =====================================

admin_button = ctk.CTkButton(
    security_check_frame,
    text="Check Administrator Privileges",
    font=("Arial", 14, "bold"),
    height=40,
    fg_color="#2563EB",
    hover_color="#1D4ED8",
    command=check_admin_privileges
)

admin_button.pack(
    fill="x",
    padx=20,
    pady=(5, 15)
)

# =====================================
# STEP 6 - WINDOWS UPDATE STATUS
# =====================================

def check_windows_updates():
    update_label = security_status_labels["Windows Update Status"]

    update_label.configure(
        text="• Windows Update: Checking...",
        text_color=MUTED
    )

    def update_worker():
        try:
            powershell_command = (
                "$session = New-Object -ComObject "
                "Microsoft.Update.Session; "
                "$searcher = $session.CreateUpdateSearcher(); "
                "$result = $searcher.Search("
                "'IsInstalled=0 and IsHidden=0'); "
                "Write-Output $result.Updates.Count"
            )

            result = subprocess.run(
                [
                    "powershell",
                    "-NoProfile",
                    "-NonInteractive",
                    "-Command",
                    powershell_command
                ],
                capture_output=True,
                text=True,
                timeout=90,
                creationflags=subprocess.CREATE_NO_WINDOW
            )

            if result.returncode != 0:
                raise RuntimeError("Windows Update query failed")

            pending_count = int(result.stdout.strip())

            if pending_count == 0:
                message = (
                    "• Windows Update: No pending updates found"
                )
                color = GREEN
            else:
                message = (
                    f"⚠ Windows Update: "
                    f"{pending_count} pending update(s) found"
                )
                color = AMBER

        except (
            OSError,
            ValueError,
            RuntimeError,
            subprocess.TimeoutExpired
        ):
            message = "• Windows Update: Status unavailable"
            color = MUTED

        def display_result():
            update_label.configure(
                text=message,
                text_color=color
            )

        app.after(0, display_result)

    threading.Thread(
        target=update_worker,
        daemon=True
    ).start()


# =====================================
# WINDOWS UPDATE BUTTON
# =====================================

update_button = ctk.CTkButton(
    security_check_frame,
    text="Check Windows Updates",
    font=("Arial", 14, "bold"),
    height=40,
    fg_color="#2563EB",
    hover_color="#1D4ED8",
    command=check_windows_updates
)

update_button.pack(
    fill="x",
    padx=20,
    pady=(5, 15)
)

# =====================================
# STEP 7 - RECENT LOGIN INFORMATION
# =====================================

def check_recent_login():

    login_label = security_status_labels[
        "Recent Login Information"
    ]

    login_label.configure(
        text="• Recent Login: Checking...",
        text_color=MUTED
    )

    def login_worker():

        try:
            powershell_command = (
                "$event = Get-WinEvent "
                "-FilterHashtable @{LogName='Security'; Id=4624} "
                "-MaxEvents 100 -ErrorAction Stop | "
                "Where-Object { "
                "$_.Properties.Count -gt 8 -and "
                "$_.Properties[8].Value -in @(2,10,11) "
                "} | Select-Object -First 1; "
                "if ($null -ne $event) { "
                "$event.TimeCreated.ToString('yyyy-MM-dd HH:mm:ss') "
                "} else { 'NO_LOGIN_FOUND' }"
            )

            result = subprocess.run(
                [
                    "powershell",
                    "-NoProfile",
                    "-NonInteractive",
                    "-Command",
                    powershell_command
                ],
                capture_output=True,
                text=True,
                timeout=30,
                creationflags=subprocess.CREATE_NO_WINDOW
            )

            if result.returncode != 0:
                raise RuntimeError("Cannot read Security log")

            output = result.stdout.strip()

            if output == "NO_LOGIN_FOUND":
                message = "• Recent Login: No matching record found"
                color = MUTED

            elif output:
                message = f"• Recent Login: {output}"
                color = BLUE

            else:
                raise RuntimeError("Empty event log response")

        except (
            OSError,
            RuntimeError,
            subprocess.TimeoutExpired
        ):
            message = "• Recent Login: Information unavailable"
            color = MUTED

        def display_result():
            login_label.configure(
                text=message,
                text_color=color
            )

        app.after(0, display_result)

    threading.Thread(
        target=login_worker,
        daemon=True
    ).start()


# =====================================
# RECENT LOGIN BUTTON
# =====================================

login_button = ctk.CTkButton(
    security_check_frame,
    text="View Recent Login",
    font=("Arial", 14, "bold"),
    height=40,
    fg_color="#2563EB",
    hover_color="#1D4ED8",
    command=check_recent_login
)

login_button.pack(
    fill="x",
    padx=20,
    pady=(5, 15)
)

# =====================================
# STEP 8 - OVERALL SECURITY SUMMARY
# =====================================

security_check_results = {}

def update_security_summary():
    attention = 0
    unavailable = 0
    not_checked = 0

    for item in security_items:
        status = security_check_results.get(item, "not_checked")

        if status == "attention":
            attention += 1
        elif status == "unavailable":
            unavailable += 1
        elif status == "not_checked":
            not_checked += 1

    security_summary.configure(
        text=(
            f"Overall: {attention} need attention | "
            f"{unavailable} unavailable | "
            f"{not_checked} not checked"
        ),
        text_color=AMBER if attention else BLUE
    )


def record_security_result(item, status):
    security_check_results[item] = status
    update_security_summary()


def run_all_security_checks():
    check_firewall()
    check_antivirus()
    check_system_user()
    check_admin_privileges()
    check_windows_updates()
    check_recent_login()


# =====================================
# RUN ALL SECURITY CHECKS BUTTON
# =====================================

run_all_button = ctk.CTkButton(
    security_check_frame,
    text="Run All Security Checks",
    font=("Arial", 15, "bold"),
    height=45,
    fg_color="#2563EB",
    hover_color="#1D4ED8",
    command=run_all_security_checks
)

run_all_button.pack(
    fill="x",
    padx=20,
    pady=(10, 15)
)

# =====================================
# MODULE 3 REDESIGN - SECURITY OVERVIEW
# Keep the original detection functions and result labels.
# =====================================
security_check_frame.configure(corner_radius=16)

# Make existing status labels look like compact status rows.
for item_name, status_widget in security_status_labels.items():
    status_widget.configure(
        fg_color="#172B43",
        corner_radius=9,
        height=46,
        font=("Arial", 13),
        anchor="w"
    )
    status_widget.pack_configure(padx=18, pady=4, ipadx=12)

security_summary.configure(
    fg_color="#142A42",
    corner_radius=9,
    height=44,
    anchor="w"
)
security_summary.pack_configure(padx=18, pady=(12, 12), ipadx=12)

# Replace the long vertical stack of action buttons with a compact grid.
security_action_specs = [
    ("Firewall", check_firewall),
    ("Antivirus", check_antivirus),
    ("OS & User", check_system_user),
    ("Admin Privileges", check_admin_privileges),
    ("Windows Updates", check_windows_updates),
    ("Recent Login", check_recent_login),
]
for old_button in (
    firewall_button, antivirus_button, system_user_button,
    admin_button, update_button, login_button
):
    old_button.pack_forget()

run_all_button.pack_forget()

ctk.CTkLabel(
    security_check_frame,
    text="INDIVIDUAL SECURITY CHECKS",
    font=("Arial", 12, "bold"),
    text_color=MUTED
).pack(anchor="w", padx=20, pady=(6, 8))

security_actions = ctk.CTkFrame(security_check_frame, fg_color="transparent")
security_actions.pack(fill="x", padx=14, pady=(0, 12))
security_actions.grid_columnconfigure(0, weight=1, uniform="security_actions")
security_actions.grid_columnconfigure(1, weight=1, uniform="security_actions")
for index, (button_text, callback) in enumerate(security_action_specs):
    ctk.CTkButton(
        security_actions,
        text=button_text,
        command=callback,
        font=("Arial", 13, "bold"),
        height=40,
        corner_radius=9,
        fg_color="#1E4167",
        hover_color="#275780"
    ).grid(row=index // 2, column=index % 2, sticky="ew", padx=5, pady=5)

run_all_button.configure(height=46, corner_radius=10)
run_all_button.pack(fill="x", padx=20, pady=(4, 18))

# Compact, explanatory overview based on actual check results.
overview_box = ctk.CTkFrame(security_check_frame, fg_color="#14263C", corner_radius=12)
overview_box.pack(fill="x", padx=18, pady=(5, 12), before=security_summary)
ctk.CTkLabel(overview_box, text="SECURITY OVERVIEW", font=("Arial", 16, "bold"),
             text_color="#E6F0FF").pack(anchor="w", padx=15, pady=(12, 7))
overview_rows = {}
for key in ("Firewall", "Antivirus", "OS Updates", "Administrator Mode"):
    line = ctk.CTkLabel(overview_box, text=f"{key}: Not checked", font=("Arial", 13),
                        text_color=MUTED, anchor="w", height=30)
    line.pack(fill="x", padx=16, pady=2)
    overview_rows[key] = line

overview_explanation = ctk.CTkLabel(overview_box, text="Run the checks to view guidance.",
                                    font=("Arial", 12), text_color=MUTED,
                                    justify="left", anchor="w", wraplength=850)
overview_explanation.pack(fill="x", padx=16, pady=(10, 15))

def refresh_security_overview():
    statuses = {}
    guidance = []
    # Text is produced by the existing detection functions, not assumed.
    firewall = security_status_labels["Firewall Status"].cget("text").lower()
    if "enabled (all profiles)" in firewall:
        statuses["Firewall"] = ("✓ Enabled", GREEN, "ok")
    elif "disabled" in firewall or "attention" in firewall:
        statuses["Firewall"] = ("⚠ Attention", AMBER, "attention")
        guidance.append("Firewall: One or more profiles may be disabled. Review Windows Firewall settings.")
    else:
        statuses["Firewall"] = ("— Not verified", MUTED, "unknown")
        guidance.append("Firewall: Run the check to confirm the current configuration.")

    antivirus = security_status_labels["Antivirus Status"].cget("text").lower()
    if "antivirus detected:" in antivirus:
        statuses["Antivirus"] = ("✓ Detected (activity unverified)", GREEN, "ok")
        guidance.append("Antivirus: A product is registered; this check does not confirm real-time protection is active.")
    elif "no registered product" in antivirus:
        statuses["Antivirus"] = ("⚠ Attention", AMBER, "attention")
        guidance.append("Antivirus: No registered product was detected. Review Windows Security.")
    else:
        statuses["Antivirus"] = ("— Not verified", MUTED, "unknown")
        guidance.append("Antivirus: Run the check to identify registered protection.")

    updates = security_status_labels["Windows Update Status"].cget("text").lower()
    if "no pending updates" in updates:
        statuses["OS Updates"] = ("✓ No pending updates found", GREEN, "ok")
    elif "pending update(s) found" in updates:
        statuses["OS Updates"] = ("⚠ Attention", AMBER, "attention")
        guidance.append("OS Updates: Pending updates were found. Review and schedule installation.")
    elif "checking" in updates:
        statuses["OS Updates"] = ("… Checking", BLUE, "unknown")
    else:
        statuses["OS Updates"] = ("— Not verified", MUTED, "unknown")
        guidance.append("OS Updates: Status is not confirmed; run the Windows Update check.")

    admin = security_status_labels["Administrator Privilege Status"].cget("text").lower()
    if "with administrator privileges" in admin:
        statuses["Administrator Mode"] = ("⚠ Yes — elevated", AMBER, "attention")
        guidance.append("Administrator Mode: The app is elevated. Use administrator privileges only when needed.")
    elif "standard privileges" in admin:
        statuses["Administrator Mode"] = ("✓ No — standard privileges", GREEN, "ok")
    else:
        statuses["Administrator Mode"] = ("— Not verified", MUTED, "unknown")
        guidance.append("Administrator Mode: Run the privileges check to see whether the app is elevated.")

    attention = sum(state == "attention" for _, _, state in statuses.values())
    unknown = sum(state == "unknown" for _, _, state in statuses.values())
    for key, (message, color, _) in statuses.items():
        overview_rows[key].configure(text=f"{key}: {message}", text_color=color)
    if unknown:
        summary = f"Overall: {attention} item(s) need attention; {unknown} not verified."
    else:
        summary = f"Overall: {attention} item(s) require attention." if attention else "Overall: No issues identified by these four checks."
    security_summary.configure(text=summary, text_color=AMBER if attention else BLUE)
    overview_explanation.configure(text="\n".join(guidance) if guidance else
                                   "These checks provide guidance, not a complete security assessment.")
    app.after(2000, refresh_security_overview)

refresh_security_overview()

# =====================================
# MAINTENANCE TOOLS LIST
# =====================================

maintenance_items = [
    "Disk Space Check",
    "Temporary File Information / Cleanup",
    "System Uptime",
    "Windows Update Status",
    "Running Process Viewer",
    "Basic System Information Report",
    "Refresh / Re-scan System"
]


# =====================================
# MAINTENANCE TOOLS SECTION
# =====================================

maintenance_frame = ctk.CTkFrame(
    security_page,
    fg_color=CARD,
    corner_radius=12,
    border_width=1,
    border_color=BORDER
)

maintenance_frame.pack(
    fill="x",
    padx=15,
    pady=10
)
maintenance_items = [
    "Disk Space Check",
    "Temporary File Information / Cleanup",
    "System Uptime",
    "Windows Update Status",
    "Running Process Viewer",
    "Basic System Information Report",
    "Refresh / Re-scan System"
]

for item in maintenance_items:
    ctk.CTkLabel(
        maintenance_frame,
        text=f"• {item}",
        font=("Arial", 14),
        text_color=MUTED,
        anchor="w"
    ).pack(
        fill="x",
        padx=20,
        pady=6
    )

# =====================================
# STEP 9 - DISK SPACE CHECK
# =====================================

disk_check_frame = ctk.CTkFrame(
    maintenance_frame,
    fg_color=BG,
    corner_radius=10
)

disk_check_frame.pack(
    fill="x",
    padx=15,
    pady=(15, 20)
)

  
def check_disk_space():
    """Read C: drive storage and update the maintenance display."""
    try:
        disk = psutil.disk_usage("C:\\")
        total = disk.total / (1024 ** 3)
        used = disk.used / (1024 ** 3)
        free = disk.free / (1024 ** 3)
        percentage = disk.percent

        disk_info_label.configure(
            text=(f"Drive: C:  |  Total: {total:.2f} GB  |  "
                  f"Used: {used:.2f} GB  |  Free: {free:.2f} GB"),
            text_color=MUTED
        )
        disk_percent_label.configure(text=f"{percentage:.1f}% USED")
        disk_progress_bar.set(max(0, min(1, percentage / 100)))

        if percentage >= 90:
            status = "CRITICAL — Storage is almost full"
            guidance = "Less than 10% of storage remains. Review large files and free space soon."
            color = RED
        elif percentage >= 75:
            status = "WARNING — Storage is getting full"
            guidance = "Storage usage is elevated. Consider removing unnecessary files or moving backups."
            color = AMBER
        else:
            status = "NORMAL — Sufficient free space"
            guidance = "Storage usage is within the normal range. Continue checking it regularly."
            color = GREEN

        disk_status_label.configure(text=f"Status: {status}", text_color=color)
        disk_progress_bar.configure(progress_color=color)
        disk_guidance_label.configure(text=guidance)
    except (OSError, ValueError, Exception) as error:
        disk_info_label.configure(text="Unable to retrieve C: drive information.", text_color=RED)
        disk_percent_label.configure(text="—")
        disk_progress_bar.set(0)
        disk_status_label.configure(text="Status: Unavailable", text_color=MUTED)
        disk_guidance_label.configure(text="Check whether the C: drive is accessible, then try again.")
        print("Disk Space Check error:", error)


# =====================================
# DISK SPACE MONITOR DISPLAY
# =====================================

ctk.CTkLabel(
    disk_check_frame,
    text="DISK SPACE MONITOR",
    font=("Arial", 18, "bold"),
    text_color=BLUE
).pack(
    anchor="w",
    padx=15,
    pady=(15, 10)
)

disk_info_label = ctk.CTkLabel(
    disk_check_frame,
    text="Click Check Disk Space to view storage information.",
    font=("Arial", 14),
    text_color=MUTED,
    justify="left",
    anchor="w"
)

disk_info_label.pack(
    fill="x",
    padx=15,
    pady=10
)

disk_status_label = ctk.CTkLabel(
    disk_check_frame,
    text="Status: Not checked",
    font=("Arial", 14, "bold"),
    text_color=MUTED
)

disk_status_label.pack(
    anchor="w",
    padx=15,
    pady=(0, 10)
)

# Disk usage visualization and guided interpretation.
disk_percent_label = ctk.CTkLabel(
    disk_check_frame, text="—", font=("Arial", 25, "bold"), text_color="#E6F0FF"
)
disk_percent_label.pack(anchor="w", padx=15, pady=(2, 6))

disk_progress_bar = ctk.CTkProgressBar(
    disk_check_frame, height=12, corner_radius=7,
    fg_color="#263B55", progress_color=BLUE
)
disk_progress_bar.pack(fill="x", padx=15, pady=(0, 14))
disk_progress_bar.set(0)

disk_guidance_label = ctk.CTkLabel(
    disk_check_frame,
    text="Run the disk check to see what your storage usage means.",
    font=("Arial", 13), text_color=MUTED, anchor="w",
    justify="left", wraplength=780
)
disk_guidance_label.pack(fill="x", padx=15, pady=(0, 12))

# CHECK DISK BUTTON
disk_check_button = ctk.CTkButton(
    disk_check_frame,
    text="Check Disk Space",
    font=("Arial", 14, "bold"),
    height=40,
    fg_color="#2563EB",
    hover_color="#1D4ED8",
    command=check_disk_space
)

disk_check_button.pack(
    fill="x",
    padx=15,
    pady=(5, 15)
)


# =====================================
# STEP 10 - TEMPORARY FILE MONITOR
# =====================================

temp_frame = ctk.CTkFrame(
    maintenance_frame,
    fg_color=BG,
    corner_radius=10
)

temp_frame.pack(
    fill="x",
    padx=15,
    pady=(10, 20)
)

ctk.CTkLabel(
    temp_frame,
    text="TEMPORARY FILE MONITOR",
    font=("Arial", 18, "bold"),
    text_color=BLUE
).pack(
    anchor="w",
    padx=15,
    pady=(15, 10)
)

temp_info_label = ctk.CTkLabel(
    temp_frame,
    text="Click Check Temporary Files to scan.",
    font=("Arial", 14),
    text_color=MUTED,
    justify="left",
    anchor="w"
)

temp_info_label.pack(
    fill="x",
    padx=15,
    pady=10
)

temp_status_label = ctk.CTkLabel(
    temp_frame,
    text="Status: Not checked",
    font=("Arial", 14, "bold"),
    text_color=MUTED
)

temp_status_label.pack(
    anchor="w",
    padx=15,
    pady=(0, 10)
)


# =====================================
# TEMPORARY FILE SCANNING FUNCTION
# =====================================

def check_temp_files():

    temp_info_label.configure(
        text="Scanning temporary files...",
        text_color=MUTED
    )

    temp_status_label.configure(
        text="Status: Scanning...",
        text_color=BLUE
    )

    def scan_worker():
        try:
            temp_folder = tempfile.gettempdir()

            total_files = 0
            total_size = 0
            skipped_files = 0

            for root, dirs, files in os.walk(
                temp_folder,
                followlinks=False
            ):
                # Do not descend into linked directories
                dirs[:] = [
                    d for d in dirs
                    if not os.path.islink(os.path.join(root, d))
                ]

                for filename in files:
                    file_path = os.path.join(root, filename)

                    try:
                        if os.path.islink(file_path):
                            continue

                        total_size += os.path.getsize(file_path)
                        total_files += 1

                    except OSError:
                        skipped_files += 1

            total_mb = total_size / (1024 ** 2)

            message = (
                f"Temporary Folder: {temp_folder}\n"
                f"Files Found: {total_files}\n"
                f"Total Size: {total_mb:.2f} MB\n"
                f"Files Skipped: {skipped_files}"
            )

            status = "Status: Scan completed. No files deleted."
            color = GREEN
            stats = (total_files, total_mb, skipped_files)

        except Exception as error:
            message = f"Scan error: {error}"
            status = "Status: Scan failed"
            color = RED
            stats = None

        def show_result():
            temp_info_label.configure(
                text=message,
                text_color=MUTED
            )

            temp_status_label.configure(
                text=status,
                text_color=color
            )
            if stats is not None:
                count, size_mb, skipped = stats
                temp_files_value.configure(text=f"{count:,}")
                temp_size_value.configure(text=f"{size_mb:,.2f} MB")
                temp_skipped_value.configure(text=str(skipped))
                temp_guidance_label.configure(
                    text=("Some files could not be read. This is common for files currently in use. "
                          "Scanning only reports information; no files were deleted."
                          if skipped else
                          "Scan completed. These are temporary files, but not all are safe to remove. "
                          "Use the separate cleanup button only after reviewing its confirmation."),
                    text_color=MUTED
                )
            else:
                temp_guidance_label.configure(text="Scan could not finish. Try again later.", text_color=AMBER)

        app.after(0, show_result)

    threading.Thread(
        target=scan_worker,
        daemon=True
    ).start()


# Compact scan overview. Values are updated only when a scan finishes.
temp_stats = ctk.CTkFrame(temp_frame, fg_color="transparent")
temp_stats.pack(fill="x", padx=12, pady=(2, 10))
for col in range(3):
    temp_stats.grid_columnconfigure(col, weight=1, uniform="temp_stats")

def temp_stat_card(column, heading):
    card = ctk.CTkFrame(temp_stats, fg_color="#172B43", corner_radius=10)
    card.grid(row=0, column=column, sticky="nsew", padx=4)
    ctk.CTkLabel(card, text=heading, font=("Arial", 12), text_color=MUTED).pack(pady=(12, 3))
    value = ctk.CTkLabel(card, text="—", font=("Arial", 20, "bold"), text_color=BLUE)
    value.pack(pady=(0, 12))
    return value

temp_files_value = temp_stat_card(0, "FILES FOUND")
temp_size_value = temp_stat_card(1, "TOTAL SIZE")
temp_skipped_value = temp_stat_card(2, "FILES SKIPPED")

temp_guidance_label = ctk.CTkLabel(
    temp_frame,
    text="Scan to review temporary file usage. Scanning does not delete files.",
    text_color=MUTED, font=("Arial", 12), justify="left", anchor="w", wraplength=850
)
temp_guidance_label.pack(fill="x", padx=15, pady=(0, 12))

# =====================================
# TEMPORARY FILE CHECK BUTTON
# =====================================

temp_check_button = ctk.CTkButton(
    temp_frame,
    text="Check Temporary Files",
    font=("Arial", 14, "bold"),
    height=40,
    fg_color="#2563EB",
    hover_color="#1D4ED8",
    command=check_temp_files
)

temp_check_button.pack(
    fill="x",
    padx=15,
    pady=(5, 15)
)


# =====================================
# STEP 11 - SAFE TEMPORARY FILE CLEANUP
# =====================================

# Separate cleanup from the read-only temporary file scan.
cleanup_frame = ctk.CTkFrame(
    maintenance_frame, fg_color="#10243A", corner_radius=13,
    border_width=1, border_color=BORDER
)
cleanup_frame.pack(fill="x", padx=15, pady=(0, 20))

ctk.CTkLabel(
    cleanup_frame, text="OLD TEMPORARY FILE CLEANUP",
    font=("Arial", 18, "bold"), text_color=AMBER
).pack(anchor="w", padx=18, pady=(17, 5))

ctk.CTkLabel(
    cleanup_frame,
    text="Optional maintenance • Deletes only eligible files after your confirmation",
    font=("Arial", 12), text_color=MUTED, anchor="w"
).pack(fill="x", padx=18, pady=(0, 12))

cleanup_safety = ctk.CTkFrame(cleanup_frame, fg_color="#192F46", corner_radius=10)
cleanup_safety.pack(fill="x", padx=18, pady=(0, 12))
ctk.CTkLabel(
    cleanup_safety,
    text=("WHAT THIS TOOL DOES\n"
          "• Looks at regular files directly inside your user Temp folder\n"
          "• Only considers files older than 7 days\n"
          "• Shows a confirmation with the file count and estimated size\n"
          "• Skips inaccessible or changed files; never removes folders"),
    font=("Arial", 12), text_color="#C4D7EC",
    justify="left", anchor="w"
).pack(fill="x", padx=15, pady=12)

# Only files older than 7 days are eligible.
TEMP_FILE_MIN_AGE_DAYS = 7

temp_cleanup_label = ctk.CTkLabel(
    cleanup_frame,
    text="Cleanup has not been performed.",
    font=("Arial", 14),
    text_color=MUTED,
    justify="left",
    anchor="w"
)

temp_cleanup_label.pack(
    fill="x",
    padx=15,
    pady=(5, 10)
)


def cleanup_temp_files():
    temp_folder = os.path.realpath(tempfile.gettempdir())
    cutoff = time.time() - (TEMP_FILE_MIN_AGE_DAYS * 86400)

    # Preview eligible files first.
    candidates = []
    total_bytes = 0

    try:
        with os.scandir(temp_folder) as entries:
            for entry in entries:
                try:
                    # Only regular files directly inside Temp.
                    # No folders or symbolic links.
                    if not entry.is_file(follow_symlinks=False):
                        continue

                    stat = entry.stat(follow_symlinks=False)

                    if stat.st_mtime < cutoff:
                        candidates.append(
                            (entry.path, stat.st_mtime)
                        )
                        total_bytes += stat.st_size

                except OSError:
                    continue

    except OSError as error:
        messagebox.showerror(
            "Cleanup Error",
            f"Cannot access temporary folder:\n{error}"
        )
        return

    if not candidates:
        temp_cleanup_label.configure(
            text="No eligible temporary files found.",
            text_color=GREEN
        )
        return

    size_mb = total_bytes / (1024 ** 2)

    confirmed = messagebox.askyesno(
        "Confirm Temporary File Cleanup",
        f"Temporary folder:\n{temp_folder}\n\n"
        f"Eligible files: {len(candidates)}\n"
        f"Estimated size: {size_mb:.2f} MB\n\n"
        f"Only files older than "
        f"{TEMP_FILE_MIN_AGE_DAYS} days "
        f"directly inside this folder "
        f"will be targeted.\n\n"
        "Files will be permanently deleted.\n"
        "This cannot be undone.\n\n"
        "Do you want to continue?"
    )

    if not confirmed:
        temp_cleanup_label.configure(
            text="Cleanup cancelled. No files deleted.",
            text_color=MUTED
        )
        return

    temp_cleanup_button.configure(state="disabled")

    temp_cleanup_label.configure(
        text="Cleaning eligible temporary files...",
        text_color=BLUE
    )

    def cleanup_worker():
        deleted = 0
        skipped = 0
        freed_bytes = 0

        for path, original_mtime in candidates:
            try:
                # Recheck the file before deleting it.
                if os.path.islink(path):
                    skipped += 1
                    continue

                if os.path.dirname(
                    os.path.realpath(path)
                ) != temp_folder:
                    skipped += 1
                    continue

                stat = os.stat(
                    path,
                    follow_symlinks=False
                )

                if (
                    not os.path.isfile(path)
                    or stat.st_mtime != original_mtime
                    or stat.st_mtime >= cutoff
                ):
                    skipped += 1
                    continue

                os.remove(path)
                deleted += 1
                freed_bytes += stat.st_size

            except OSError:
                # Locked or inaccessible files are skipped.
                skipped += 1

        freed_mb = freed_bytes / (1024 ** 2)

        def show_cleanup_result():
            temp_cleanup_label.configure(
                text=(
                    f"Cleanup completed.\n"
                    f"Files deleted: {deleted}\n"
                    f"Files skipped: {skipped}\n"
                    f"Estimated space freed: "
                    f"{freed_mb:.2f} MB"
                ),
                text_color=GREEN if skipped == 0 else AMBER
            )

            temp_cleanup_button.configure(state="normal")

        app.after(0, show_cleanup_result)

    threading.Thread(
        target=cleanup_worker,
        daemon=True
    ).start()


# =====================================
# TEMPORARY FILE CLEANUP BUTTON
# =====================================

temp_cleanup_button = ctk.CTkButton(
    cleanup_frame,
    text="Review and Clean Old Temporary Files",
    font=("Arial", 14, "bold"),
    height=40,
    fg_color="#B45309",
    hover_color="#92400E",
    command=cleanup_temp_files
)

temp_cleanup_button.pack(
    fill="x",
    padx=15,
    pady=(5, 18)
)

# =====================================
# STEP 12 - REDESIGNED SYSTEM UPTIME MONITOR
# =====================================
uptime_frame = ctk.CTkFrame(
    maintenance_frame, fg_color="#102238", corner_radius=14,
    border_width=1, border_color=BORDER
)
uptime_frame.pack(fill="x", padx=15, pady=(10, 20))

ctk.CTkLabel(
    uptime_frame, text="SYSTEM UPTIME MONITOR",
    font=("Arial", 18, "bold"), text_color=BLUE
).pack(anchor="w", padx=18, pady=(17, 4))
ctk.CTkLabel(
    uptime_frame, text="See how long Windows has been running since its last boot.",
    font=("Arial", 12), text_color=MUTED
).pack(anchor="w", padx=18, pady=(0, 14))

uptime_tiles = ctk.CTkFrame(uptime_frame, fg_color="transparent")
uptime_tiles.pack(fill="x", padx=13)
for column in range(3):
    uptime_tiles.grid_columnconfigure(column, weight=1, uniform="uptime")

def make_uptime_tile(column, heading):
    tile = ctk.CTkFrame(uptime_tiles, fg_color="#192F49", corner_radius=10)
    tile.grid(row=0, column=column, sticky="nsew", padx=5, pady=4)
    ctk.CTkLabel(tile, text=heading, font=("Arial", 12),
                 text_color=MUTED).pack(pady=(13, 3))
    value = ctk.CTkLabel(tile, text="--", font=("Arial", 25, "bold"),
                         text_color="#EAF2FF")
    value.pack(pady=(0, 13))
    return value

uptime_days_value = make_uptime_tile(0, "DAYS")
uptime_hours_value = make_uptime_tile(1, "HOURS")
uptime_minutes_value = make_uptime_tile(2, "MINUTES")

uptime_info_label = ctk.CTkLabel(
    uptime_frame, text="Last boot: Not checked", font=("Arial", 13),
    text_color=MUTED, anchor="w"
)
uptime_info_label.pack(fill="x", padx=20, pady=(15, 5))

uptime_status_label = ctk.CTkLabel(
    uptime_frame,
    text="Select Check System Uptime to retrieve the latest information.",
    font=("Arial", 12), text_color=MUTED, justify="left",
    anchor="w", wraplength=790
)
uptime_status_label.pack(fill="x", padx=20, pady=(0, 12))

def check_system_uptime():
    try:
        boot_timestamp = psutil.boot_time()
        boot_time = datetime.fromtimestamp(boot_timestamp)
        uptime_seconds = max(0, int(time.time() - boot_timestamp))
        days, remainder = divmod(uptime_seconds, 86400)
        hours, remainder = divmod(remainder, 3600)
        minutes, seconds = divmod(remainder, 60)

        uptime_days_value.configure(text=str(days))
        uptime_hours_value.configure(text=f"{hours:02d}")
        uptime_minutes_value.configure(text=f"{minutes:02d}")
        uptime_info_label.configure(
            text=f"Last boot: {boot_time.strftime('%B %d, %Y at %I:%M:%S %p')}  |  {seconds} seconds",
            text_color=MUTED
        )
        uptime_status_label.configure(
            text="Information retrieved successfully. A long uptime is not necessarily a problem. "
                 "Restart when needed for updates or troubleshooting. "
                 "Windows Fast Startup can affect the reported last boot time.",
            text_color=GREEN
        )
    except Exception as error:
        uptime_days_value.configure(text="--")
        uptime_hours_value.configure(text="--")
        uptime_minutes_value.configure(text="--")
        uptime_info_label.configure(text="Last boot: Unavailable", text_color=MUTED)
        uptime_status_label.configure(
            text=f"Unable to retrieve system uptime: {error}", text_color=RED
        )

uptime_check_button = ctk.CTkButton(
    uptime_frame, text="Check System Uptime", font=("Arial", 14, "bold"),
    height=42, corner_radius=9, fg_color="#2563EB",
    hover_color="#1D4ED8", command=check_system_uptime
)
uptime_check_button.pack(fill="x", padx=18, pady=(4, 18))

# =====================================
# STEP 13 - RUNNING PROCESS VIEWER (REDESIGNED)
# =====================================
process_frame = ctk.CTkFrame(
    maintenance_frame, fg_color="#101F33", corner_radius=14,
    border_width=1, border_color=BORDER
)
process_frame.pack(fill="x", padx=15, pady=(10, 20))

ctk.CTkLabel(
    process_frame, text="RUNNING PROCESS VIEWER",
    font=("Arial", 18, "bold"), text_color=BLUE
).pack(anchor="w", padx=18, pady=(18, 5))
ctk.CTkLabel(
    process_frame,
    text="See which applications use the most CPU or memory. Read-only: no processes are stopped.",
    font=("Arial", 12), text_color=MUTED, anchor="w"
).pack(fill="x", padx=18, pady=(0, 12))

process_controls = ctk.CTkFrame(process_frame, fg_color="transparent")
process_controls.pack(fill="x", padx=18, pady=(0, 10))
ctk.CTkLabel(process_controls, text="Sort by", text_color=MUTED,
             font=("Arial", 13)).pack(side="left", padx=(0, 10))
process_sort_var = ctk.StringVar(value="Memory")
process_sort_menu = ctk.CTkOptionMenu(
    process_controls, variable=process_sort_var,
    values=["Memory", "CPU"], width=150, height=34,
    fg_color="#1E4167", button_color="#275780"
)
process_sort_menu.pack(side="left")

process_summary_label = ctk.CTkLabel(
    process_frame, text="Click Refresh Processes to load the top 20.",
    font=("Arial", 13), text_color=MUTED, anchor="w"
)
process_summary_label.pack(fill="x", padx=18, pady=(0, 10))

process_list_frame = ctk.CTkScrollableFrame(
    process_frame, fg_color="#0D1B2D", height=330, corner_radius=10
)
process_list_frame.pack(fill="x", padx=18, pady=(0, 12))

process_columns = [("PID", 78), ("PROCESS", 270), ("CPU %", 95), ("MEMORY (MB)", 140)]

def render_process_rows(rows, count, skipped, sort_mode):
    for child in process_list_frame.winfo_children():
        child.destroy()

    def make_row(values, header=False, index=0):
        bg = "#243B57" if header else (
            "#14273D" if index % 2 == 0 else "#102036"
        )

        row = ctk.CTkFrame(
            process_list_frame,
            fg_color=bg,
            corner_radius=6
        )
        row.pack(fill="x", pady=2)

        columns = [
            ("Process Name", 240),
            ("PID", 90),
            ("CPU %", 100),
            ("Memory %", 110)
        ]

        for (heading, width), value in zip(columns, values):
            ctk.CTkLabel(
                row,
                text=str(value),
                width=width,
                height=32,
                font=("Arial", 12, "bold" if header else "normal"),
                text_color="#E5F0FF" if header else MUTED,
                anchor="w"
            ).pack(side="left", padx=7, pady=2)

    make_row(["Process Name", "PID", "CPU %", "Memory %"], header=True)
    for i, (pid, name, cpu, mem) in enumerate(rows):
        make_row([pid, name[:35], f"{cpu:.1f}%", f"{mem:.1f}"], index=i)
    process_summary_label.configure(
        text=f"Found: {count} | Top {len(rows)} by {sort_mode.lower()} | Skipped: {skipped}",
        text_color=GREEN
    )
    process_refresh_button.configure(state="normal")
    process_sort_menu.configure(state="normal")


def check_running_processes():
    sort_mode = process_sort_var.get()
    process_summary_label.configure(text="Measuring running processes...", text_color=BLUE)
    process_refresh_button.configure(state="disabled")
    process_sort_menu.configure(state="disabled")

    def worker():
        try:
            # Initialize counters first, then take one short shared sample.
            candidates = []
            skipped = 0
            for proc in psutil.process_iter(["pid", "name", "memory_info"]):
                try:
                    proc.cpu_percent(interval=None)
                    candidates.append(proc)
                except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                    skipped += 1
            time.sleep(0.3)
            rows = []
            for proc in candidates:
                try:
                    info = proc.as_dict(attrs=["pid", "name", "memory_info"])
                    mem = info["memory_info"]
                    rows.append((info["pid"], info["name"] or "Unknown",
                                 proc.cpu_percent(interval=None),
                                 mem.rss / (1024 ** 2) if mem else 0.0))
                except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                    skipped += 1
            key_index = 2 if sort_mode == "CPU" else 3
            rows.sort(key=lambda row: row[key_index], reverse=True)
            top_rows = rows[:20]
            app.after(0, lambda: render_process_rows(top_rows, len(rows), skipped, sort_mode))
        except Exception as exc:
            error_text = str(exc)
            def show_error():
                process_summary_label.configure(text=f"Process scan unavailable: {error_text}", text_color=RED)
                process_refresh_button.configure(state="normal")
                process_sort_menu.configure(state="normal")
            app.after(0, show_error)

    threading.Thread(target=worker, daemon=True).start()

process_refresh_button = ctk.CTkButton(
    process_frame, text="Refresh Processes", font=("Arial", 14, "bold"),
    height=42, corner_radius=9, fg_color="#2563EB", hover_color="#1D4ED8",
    command=check_running_processes
)
process_refresh_button.pack(fill="x", padx=18, pady=(0, 18))


# =====================================
# STEP 14 - SYSTEM INFORMATION REPORT
# =====================================

system_report_frame = ctk.CTkFrame(
    maintenance_frame,
    fg_color=BG,
    corner_radius=10
)

system_report_frame.pack(
    fill="x",
    padx=15,
    pady=(10, 20)
)

ctk.CTkLabel(
    system_report_frame,
    text="BASIC SYSTEM INFORMATION REPORT",
    font=("Arial", 18, "bold"),
    text_color=BLUE
).pack(
    anchor="w",
    padx=15,
    pady=(15, 10)
)

ctk.CTkLabel(
    system_report_frame,
    text="View and save basic computer information.",
    font=("Arial", 13),
    text_color=MUTED
).pack(
    anchor="w",
    padx=15,
    pady=(0, 10)
)

# REPORT DISPLAY
system_report_textbox = ctk.CTkTextbox(
    system_report_frame,
    height=300,
    font=("Consolas", 13),
    fg_color=CARD,
    text_color="white",
    wrap="word"
)

system_report_textbox.pack(
    fill="x",
    padx=15,
    pady=10
)

system_report_textbox.insert(
    "1.0",
    "Click Generate System Report to view information."
)

system_report_textbox.configure(state="disabled")

# STORES THE CURRENT REPORT
current_system_report = ""


# =====================================
# GENERATE SYSTEM REPORT
# =====================================

def generate_system_report():
    global current_system_report

    try:
        hostname = socket.gethostname()

        os_name = platform.system()
        os_release = platform.release()
        os_version = platform.version()
        architecture = platform.machine()

        processor = platform.processor() or "Unavailable"

        cpu_cores = psutil.cpu_count(logical=False)
        logical_cpus = psutil.cpu_count(logical=True)

        memory = psutil.virtual_memory()
        total_ram = memory.total / (1024 ** 3)
        available_ram = memory.available / (1024 ** 3)

        disk = psutil.disk_usage("C:\\")
        total_disk = disk.total / (1024 ** 3)
        free_disk = disk.free / (1024 ** 3)

        boot_time = datetime.fromtimestamp(
            psutil.boot_time()
        ).strftime("%Y-%m-%d %I:%M:%S %p")

        report_date = datetime.now().strftime(
            "%Y-%m-%d %I:%M:%S %p"
        )

        uptime_seconds = max(0, int(time.time() - psutil.boot_time()))
        uptime_days, remainder = divmod(uptime_seconds, 86400)
        uptime_hours, remainder = divmod(remainder, 3600)
        uptime_minutes = remainder // 60
        uptime_text = f"{uptime_days} day(s), {uptime_hours} hour(s), {uptime_minutes} minute(s)"

        # Use existing check labels; do not claim an unchecked item is safe.
        security_lines = []
        for check_name, status_label in security_status_labels.items():
            security_lines.append(f"{check_name}: {status_label.cget('text').strip()}")
        security_text = "\n".join(security_lines)

        current_system_report = (
            "========================================\n"
            "       AMUALLA DASHBOARD REPORT\n"
            "========================================\n\n"
            f"Report Generated: {report_date}\n\n"

            "SYSTEM INFORMATION\n"
            "----------------------------------------\n"
            f"Hostname: {hostname}\n"
            f"Operating System: {os_name} {os_release}\n"
            f"OS Version: {os_version}\n"
            f"Architecture: {architecture}\n"
            f"Processor: {processor}\n\n"

            "CPU INFORMATION\n"
            "----------------------------------------\n"
            f"Physical CPU Cores: {cpu_cores}\n"
            f"Logical CPUs: {logical_cpus}\n\n"

            "MEMORY INFORMATION\n"
            "----------------------------------------\n"
            f"Total RAM: {total_ram:.2f} GB\n"
            f"Available RAM: {available_ram:.2f} GB\n\n"

            "DISK INFORMATION (C: DRIVE)\n"
            "----------------------------------------\n"
            f"Total Storage: {total_disk:.2f} GB\n"
            f"Free Storage: {free_disk:.2f} GB\n"
            f"Disk Usage: {disk.percent:.1f}%\n\n"

            "SYSTEM STARTUP\n"
            "----------------------------------------\n"
            f"Last Boot Time: {boot_time}\n"
            f"System Uptime: {uptime_text}\n\n"

            "SECURITY CHECK RESULTS (LAST CHECKED)\n"
            "----------------------------------------\n"
            f"{security_text}\n\n"
            "Note: Results reflect checks performed in this session.\n"
            "Not checked or unavailable does not mean secure.\n"
            "Antivirus detection alone does not verify active protection.\n\n"

            "========================================\n"
            "Generated by AmuallaDashboard\n"
            "========================================"
        )

        system_report_textbox.configure(state="normal")
        system_report_textbox.delete("1.0", "end")
        system_report_textbox.insert(
            "1.0",
            current_system_report
        )
        system_report_textbox.configure(state="disabled")

    except Exception as error:
        messagebox.showerror(
            "Report Error",
            f"Unable to generate report:\n{error}"
        )


# =====================================
# SAVE SYSTEM REPORT
# =====================================

def save_system_report():
    if not current_system_report:
        messagebox.showwarning(
            "No Report",
            "Generate a system report first."
        )
        return

    file_path = filedialog.asksaveasfilename(
        title="Save System Information Report",
        defaultextension=".txt",
        filetypes=[
            ("Text Files", "*.txt")
        ],
        initialfile="AmuallaDashboard-System-Report.txt"
    )

    if not file_path:
        return

    try:
        with open(
            file_path,
            "w",
            encoding="utf-8"
        ) as file:
            file.write(current_system_report)

        messagebox.showinfo(
            "Report Saved",
            "System information report saved successfully."
        )

    except OSError as error:
        messagebox.showerror(
            "Save Error",
            f"Unable to save report:\n{error}"
        )


# =====================================
# REPORT BUTTONS
# =====================================

generate_report_button = ctk.CTkButton(
    system_report_frame,
    text="Generate System Report",
    font=("Arial", 14, "bold"),
    height=40,
    fg_color="#2563EB",
    hover_color="#1D4ED8",
    command=generate_system_report
)

generate_report_button.pack(
    fill="x",
    padx=15,
    pady=(5, 8)
)

save_report_button = ctk.CTkButton(
    system_report_frame,
    text="Save Report as TXT",
    font=("Arial", 14, "bold"),
    height=40,
    fg_color="#0F766E",
    hover_color="#115E59",
    command=save_system_report
)

save_report_button.pack(
    fill="x",
    padx=15,
    pady=(0, 15)
)

# =====================================
# STEP 15 - REFRESH / RE-SCAN SYSTEM
# =====================================

refresh_system_frame = ctk.CTkFrame(
    maintenance_frame,
    fg_color=BG,
    corner_radius=10
)

refresh_system_frame.pack(
    fill="x",
    padx=15,
    pady=(10, 20)
)

ctk.CTkLabel(
    refresh_system_frame,
    text="REFRESH / RE-SCAN SYSTEM",
    font=("Arial", 18, "bold"),
    text_color=BLUE
).pack(
    anchor="w",
    padx=15,
    pady=(15, 10)
)

ctk.CTkLabel(
    refresh_system_frame,
    text=(
        "Refresh disk space, temporary files, "
        "system uptime, running processes, "
        "and system information."
    ),
    font=("Arial", 14),
    text_color=MUTED,
    justify="left",
    wraplength=600
).pack(
    fill="x",
    padx=15,
    pady=(0, 10)
)

refresh_system_status = ctk.CTkLabel(
    refresh_system_frame,
    text="Status: Ready to scan",
    font=("Arial", 14),
    text_color=MUTED,
    anchor="w"
)

refresh_system_status.pack(
    fill="x",
    padx=15,
    pady=10
)


# =====================================
# REFRESH ALL MAINTENANCE INFORMATION
# =====================================

def refresh_all_maintenance():

    refresh_system_button.configure(
        state="disabled"
    )

    refresh_system_status.configure(
        text="Status: Refreshing system information...",
        text_color=BLUE
    )

    try:
        # Refresh disk space
        check_disk_space()

        # Refresh temporary file information
        check_temp_files()

        # Refresh system uptime
        check_system_uptime()

        # Refresh running processes
        check_running_processes()

        # Generate updated system report
        generate_system_report()

        refresh_system_status.configure(
            text=(
                "Status: Refresh started successfully. "
                "Some results may take a few seconds."
            ),
            text_color=GREEN
        )

    except Exception as error:

        refresh_system_status.configure(
            text=f"Status: Refresh error - {error}",
            text_color=RED
        )

    finally:
        refresh_system_button.configure(
            state="normal"
        )


# =====================================
# REFRESH SYSTEM BUTTON
# =====================================

refresh_system_button = ctk.CTkButton(
    refresh_system_frame,
    text="Refresh / Re-scan System",
    font=("Arial", 14, "bold"),
    height=45,
    fg_color="#2563EB",
    hover_color="#1D4ED8",
    command=refresh_all_maintenance
)

refresh_system_button.pack(
    fill="x",
    padx=15,
    pady=(5, 15)
)




# =====================================
# PART B - MAINTENANCE TOOLS
# =====================================

maintenance_items = [
    "Disk Space Check",
    "Temporary File Information / Cleanup",
    "System Uptime",
    "Windows Update Status",
    "Running Process Viewer",
    "Basic System Information Report",
    "Refresh / Re-scan System"
]

# MODULE 1 — refreshed presentation (existing monitoring logic retained)
main_frame = ctk.CTkScrollableFrame(
    app, fg_color='transparent', corner_radius=0,
    scrollbar_button_color='#2563EB', scrollbar_button_hover_color='#1D4ED8'
)
main_frame.pack(side='left', fill='both', expand=True, padx=22, pady=18)

module_header = ctk.CTkFrame(main_frame, fg_color='transparent')
module_header.pack(fill='x', pady=(4, 18))
ctk.CTkLabel(module_header, text='RESOURCE MONITOR',
             font=('Arial', 30, 'bold'), text_color='#F3F7FF').pack(anchor='w')
ctk.CTkLabel(module_header,
             text='Live device performance and system health',
             font=('Arial', 14), text_color=MUTED).pack(anchor='w', pady=(3, 0))

system_frame = ctk.CTkFrame(main_frame, fg_color='#102239', corner_radius=16,
                            border_width=1, border_color=BORDER)
system_frame.pack(fill='x', pady=(0, 18))
ctk.CTkLabel(system_frame, text='◈  DEVICE OVERVIEW',
             font=('Arial', 17, 'bold'), text_color='#F3F7FF').pack(
                 anchor='w', padx=20, pady=(18, 10))

system_details = ctk.CTkFrame(system_frame, fg_color='transparent')
system_details.pack(fill='x', padx=18, pady=(0, 18))
system_details.grid_columnconfigure((0, 1), weight=1, uniform='system')

def system_info_tile(parent, row, column, caption, initial):
    tile = ctk.CTkFrame(parent, fg_color='#0B192B', corner_radius=10)
    tile.grid(row=row, column=column, sticky='nsew', padx=4, pady=4)
    ctk.CTkLabel(tile, text=caption, font=('Arial', 11, 'bold'),
                 text_color=BLUE).pack(anchor='w', padx=14, pady=(11, 2))
    value = ctk.CTkLabel(tile, text=initial, font=('Arial', 13),
                         text_color='#EDF4FF', anchor='w', justify='left',
                         wraplength=420)
    value.pack(fill='x', padx=14, pady=(0, 11))
    return value

hostname_label = system_info_tile(system_details, 0, 0, 'COMPUTER', 'Loading...')
os_label = system_info_tile(system_details, 0, 1, 'OPERATING SYSTEM', 'Loading...')
uptime_label = system_info_tile(system_details, 1, 0, 'SYSTEM UPTIME', 'Loading...')
system_info_tile(system_details, 1, 1, 'PLATFORM', platform.machine() or 'Unknown')

ctk.CTkLabel(main_frame, text='LIVE RESOURCE USAGE',
             font=('Arial', 17, 'bold'), text_color='#F3F7FF').pack(
                 anchor='w', pady=(0, 10))
monitor_cards_frame = ctk.CTkFrame(main_frame, fg_color='transparent')
monitor_cards_frame.pack(fill='x', pady=(0, 22))
for col in range(3):
    monitor_cards_frame.grid_columnconfigure(col, weight=1, uniform='cards')

INFO = {

    'cpu': [

        ('WHAT IS CPU?', 'The Central Processing Unit processes instructions and runs computer programs.'),

        ('WHY MONITOR IT?', 'To detect performance problems and prevent system slowdowns.'),

        ('WHAT CAUSES HIGH UTILIZATION?', 'Heavy programs, background tasks, and sometimes malware.')

    ],

    'memory': [

        ('WHAT IS RAM?', 'RAM temporarily stores data used by running programs.'),

        ('WHY MONITOR IT?', 'To identify excessive memory consumption and prevent slow performance.'),

        ('WHAT CAUSES HIGH UTILIZATION?', 'Many open applications, background processes, or memory leaks.')

    ],

    'disk': [

        ('WHAT IS DISK STORAGE?', 'Disk storage saves files, applications, and operating system data.'),

        ('WHY MONITOR IT?', 'To prevent storage shortages, failed updates, and system errors.'),

        ('WHAT CAUSES HIGH UTILIZATION?', 'Large files, applications, temporary files, backups, and logs.')

    ]

}





def make_card(column, title, kind):
    accents = {'cpu': '#60A5FA', 'memory': '#A78BFA', 'disk': '#34D399'}
    symbols = {'cpu': '▣', 'memory': '▤', 'disk': '◫'}
    accent = accents[kind]
    card = ctk.CTkFrame(monitor_cards_frame, fg_color='#102239', corner_radius=16,
                        border_width=1, border_color=BORDER)
    card.grid(row=0, column=column, sticky='nsew', padx=7, pady=3)
    card.configure(height=295)
    card.grid_propagate(False)
    header = ctk.CTkFrame(card, fg_color='transparent')
    header.pack(fill='x', padx=17, pady=(18, 7))

    status = ctk.CTkLabel(header, text='Loading', font=('Arial', 11, 'bold'),
                          fg_color='#24364F', corner_radius=9, width=75, height=26)
    status.pack(side='right')
    info_panel = ctk.CTkFrame(card, fg_color='#1B3450', corner_radius=9)
    for heading, explanation in INFO[kind]:
        ctk.CTkLabel(info_panel, text=heading, font=('Arial', 11, 'bold'),
                     wraplength=220, justify='left').pack(anchor='w', padx=11, pady=(10, 2))
        ctk.CTkLabel(info_panel, text=explanation, font=('Arial', 11),
                     wraplength=220, justify='left', text_color='#D1DCEC').pack(
                         anchor='w', padx=11, pady=(0, 5))

    def toggle():
        if info_panel.winfo_manager():
            info_panel.pack_forget()
            info_button.configure(text=f'{symbols[kind]}  {title}  ⓘ  ▾')
        else:
            info_panel.pack(fill='x', padx=14, pady=(5, 10), after=header)
            info_button.configure(text=f'{symbols[kind]}  {title}  ⓘ  ▴')

    info_button = ctk.CTkButton(header, text=f'{symbols[kind]}  {title}  ⓘ  ▾',
                                font=('Arial', 13, 'bold'), fg_color='transparent',
                                text_color=accent, hover_color='#1B3550',
                                anchor='w', width=130, command=toggle)
    info_button.pack(side='left', fill='x', expand=True)

    value = ctk.CTkLabel(card, text='Loading...', font=('Arial', 32, 'bold'),
                         text_color='#F3F7FF', anchor='w')
    value.pack(fill='x', padx=17, pady=(13, 14))
    progress = ctk.CTkProgressBar(card, height=10, corner_radius=6,
                                  progress_color=accent, fg_color='#263B55')
    progress.pack(fill='x', padx=17, pady=(0, 17))
    progress.set(0)
    details = ctk.CTkLabel(card, text='Collecting information...', font=('Arial', 12),
                           text_color=MUTED, justify='left', anchor='w', wraplength=250)
    details.pack(fill='x', padx=17, pady=(0, 8))
    note = ctk.CTkLabel(card, text='', font=('Arial', 11), text_color=MUTED,
                        justify='left', anchor='w', wraplength=250)
    note.pack(fill='x', padx=17, pady=(0, 18))
    return {'value': value, 'progress': progress, 'status': status,
            'details': details, 'note': note}


cpu_card = make_card(0, 'CPU', 'cpu')

memory_card = make_card(1, 'RAM', 'memory')

disk_card = make_card(2, 'DISK C:', 'disk')



process_frame = ctk.CTkFrame(main_frame, fg_color='#102239', corner_radius=16,
                             border_width=1, border_color=BORDER)
process_frame.pack(fill='x', pady=(0, 22))
ctk.CTkLabel(process_frame, text='TOP RUNNING PROCESSES',
             font=('Arial', 18, 'bold'), text_color='#F3F7FF').pack(
                 anchor='w', padx=20, pady=(18, 4))
ctk.CTkLabel(process_frame, text='Live process activity, updated automatically',
             font=('Arial', 12), text_color=MUTED).pack(
                 anchor='w', padx=20, pady=(0, 15))

process_columns = ctk.CTkFrame(process_frame, fg_color='transparent')
process_columns.pack(fill='x', padx=14, pady=(0, 16))
process_columns.grid_columnconfigure((0, 1), weight=1, uniform='processes')
process_columns.grid_rowconfigure(0, weight=1)

cpu_process_panel = ctk.CTkFrame(process_columns, fg_color='#0B192B', corner_radius=11)
cpu_process_panel.grid(row=0, column=0, sticky='nsew', padx=7)
ctk.CTkLabel(cpu_process_panel, text='◈  TOP 5 BY CPU', font=('Arial', 13, 'bold'),
             text_color=BLUE).pack(anchor='w', padx=13, pady=(13, 9))
cpu_process_label = ctk.CTkLabel(cpu_process_panel, text='Collecting CPU process data...',
                                 font=('Consolas', 12), justify='left', anchor='nw')
cpu_process_label.pack(fill='both', expand=True, padx=13, pady=(0, 15))

memory_process_panel = ctk.CTkFrame(process_columns, fg_color='#0B192B', corner_radius=11)
memory_process_panel.grid(row=0, column=1, sticky='nsew', padx=7)
ctk.CTkLabel(memory_process_panel, text='◈  TOP 5 BY MEMORY', font=('Arial', 13, 'bold'),
             text_color='#A78BFA').pack(anchor='w', padx=13, pady=(13, 9))
memory_process_label = ctk.CTkLabel(memory_process_panel, text='Collecting memory process data...',
                                    font=('Consolas', 12), justify='left', anchor='nw')
memory_process_label.pack(fill='both', expand=True, padx=13, pady=(0, 15))


def update_status(card, usage, normal_limit, warning_limit):

    if usage < normal_limit:

        label, color, bg = 'Normal', GREEN, '#103B2B'

    elif usage < warning_limit:

        label, color, bg = 'Warning', AMBER, '#483615'

    else:

        label, color, bg = 'Critical', RED, '#482026'

    card['status'].configure(text=label, text_color=color, fg_color=bg)

    card['progress'].set(max(0, min(usage / 100, 1)))

    card['progress'].configure(progress_color=color)

    return label





def update_system_info():

    uptime = max(0, int(time.time() - psutil.boot_time()))

    days, remainder = divmod(uptime, 86400)

    hours, remainder = divmod(remainder, 3600)

    minutes = remainder // 60

    hostname_label.configure(text=f'Computer Name: {socket.gethostname()}')

    os_label.configure(text=f'Operating System: {platform.platform()}')

    uptime_label.configure(text=f'System Uptime: {days} Days, {hours} Hours, {minutes} Minutes')

    app.after(5000, update_system_info)





def update_cpu():

    usage = psutil.cpu_percent(interval=None)

    status = update_status(cpu_card, usage, 60, 85)

    cpu_card['value'].configure(text=f'{usage:.1f}%')

    cpu_card['details'].configure(text=f'{psutil.cpu_count(logical=True)} logical cores')

    cpu_card['note'].configure(text=('CPU utilization is within the normal range.' if status == 'Normal'

                                 else 'CPU utilization is elevated; check running processes.' if status == 'Warning'

                                 else 'CPU usage is very high; investigate active processes.'))

    app.after(2000, update_cpu)





def update_memory():

    memory = psutil.virtual_memory()

    usage = memory.percent

    status = update_status(memory_card, usage, 60, 85)

    used_gb = (memory.total - memory.available) / (1024 ** 3)

    total_gb = memory.total / (1024 ** 3)

    available_gb = memory.available / (1024 ** 3)

    memory_card['value'].configure(text=f'{used_gb:.1f} / {total_gb:.1f} GB')

    memory_card['details'].configure(text=f'{usage:.1f}% in use  •  {available_gb:.1f} GB available')

    memory_card['note'].configure(text=('Memory usage is normal.' if status == 'Normal'

                                       else 'Memory usage is elevated; close unused applications.' if status == 'Warning'

                                       else 'Memory usage is very high; system may slow down.'))

    app.after(2000, update_memory)





def update_disk():

    try:

        disk = psutil.disk_usage('C:\\\\')

        usage = disk.percent

        status = update_status(disk_card, usage, 70, 90)

        disk_card['value'].configure(text=f'{usage:.1f}%')

        disk_card['details'].configure(text=f'{disk.free / (1024 ** 3):.1f} GB free  •  {disk.total / (1024 ** 3):.1f} GB total')

        disk_card['note'].configure(text=('Disk space is within the normal range.' if status == 'Normal'

                                     else 'Disk is filling up; consider freeing storage.' if status == 'Warning'

                                     else 'Disk space is critically low; free space soon.'))

    except (OSError, PermissionError):

        disk_card['value'].configure(text='Unavailable')

        disk_card['status'].configure(text='Unknown', text_color=MUTED)

        disk_card['details'].configure(text='Could not read C: drive.')

        disk_card['note'].configure(text='')

    app.after(5000, update_disk)





tracked_processes = {}





def update_processes():

    global tracked_processes

    now = time.monotonic()

    current = {}

    rows = []

    for proc in psutil.process_iter(['pid', 'name', 'memory_info', 'create_time']):

        try:

            info = proc.info

            if info['create_time'] is None:

                continue

            key = (info['pid'], info['create_time'])

            times = proc.cpu_times()

            cpu_time = times.user + times.system

            previous = tracked_processes.get(key)

            cpu = 0.0

            if previous and now > previous[1]:

                cpu = max(0.0, (cpu_time - previous[0]) / (now - previous[1]) * 100)

            current[key] = (cpu_time, now)

            memory_info = info['memory_info']

            memory_mb = memory_info.rss / (1024 ** 2) if memory_info else 0

            rows.append({'name': info['name'] or 'Unknown', 'cpu': cpu, 'memory': memory_mb})

        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess, OSError):

            continue

    tracked_processes = current



    def format_rows(selected):

        lines = [f"{'PROCESS':<22} {'CPU':>7} {'RAM':>10}", '-' * 42]

        for row in selected:

            lines.append(f"{row['name'][:22]:<22} {row['cpu']:>6.1f}% {row['memory']:>8.0f} MB")

        return '\n'.join(lines)



    cpu_process_label.configure(text=format_rows(sorted(rows, key=lambda r: r['cpu'], reverse=True)[:5]))

    memory_process_label.configure(text=format_rows(sorted(rows, key=lambda r: r['memory'], reverse=True)[:5]))

    app.after(3000, update_processes)





# Switch pages in the same application window.


def show_page(page_name):
    pages = {
        "dashboard": dashboard_page,
        "resource": main_frame,
        "network": network_page,
        "security": security_page
    }

    if page_name not in pages:
        return

    # Hide the current page
    for page in pages.values():
        page.pack_forget()

    # Display the selected page
    pages[page_name].pack(
        side="left",
        fill="both",
        expand=True,
        padx=18,
        pady=18
    )




# =====================================

# MODULE 2 - PING TEST

# =====================================



ping_frame = ctk.CTkFrame(
    network_cards_container, fg_color=CARD, corner_radius=14,
    border_width=1, border_color=BORDER
)
# Expanded below its header when selected
# Initially hidden; the toggle uses grid in the cards container.

ping_heading = ctk.CTkFrame(ping_frame, fg_color="transparent")
ping_heading.pack(fill="x", padx=20, pady=(20, 14))
ctk.CTkLabel(ping_heading, text="PING TEST", font=("Arial", 20, "bold")
             ).pack(anchor="w")
ctk.CTkLabel(ping_heading, text="Test connectivity to a device or website",
             font=("Arial", 13), text_color=MUTED).pack(anchor="w", pady=(3, 0))

ctk.CTkLabel(ping_frame, text="DESTINATION IP OR HOSTNAME",
             font=("Arial", 12, "bold"), text_color=MUTED
             ).pack(anchor="w", padx=20, pady=(0, 7))
ping_entry = ctk.CTkEntry(
    ping_frame, placeholder_text="e.g. 8.8.8.8 or google.com",
    height=46, corner_radius=9, fg_color="#14263C",
    border_color=BORDER, border_width=1
)
ping_entry.pack(fill="x", padx=20, pady=(0, 14))

# The existing run_ping function and button callback remain unchanged.
# The button is packed before the result area after it is created.
ping_result_container = ctk.CTkFrame(
    ping_frame, fg_color="#102239", corner_radius=10,
    border_width=1, border_color=BORDER
)
ctk.CTkLabel(ping_result_container, text="TEST RESULTS",
             font=("Arial", 14, "bold")
             ).pack(anchor="w", padx=15, pady=(14, 6))
ping_result = ctk.CTkTextbox(
    ping_result_container, height=145, wrap="word",
    fg_color="#102239", corner_radius=8,
    font=("Consolas", 13), text_color="#E2E8F0"
)
ping_result.pack(fill="x", padx=12, pady=(0, 12))
ping_result.insert("1.0", "Enter a destination and click Run Ping Test.")
ping_result.configure(state="disabled")


def show_ping_result(message):

    ping_result.configure(state="normal")

    ping_result.delete("1.0", "end")

    ping_result.insert("1.0", message)

    ping_result.configure(state="disabled")

    ping_button.configure(state="normal")





def run_ping():

    destination = ping_entry.get().strip()



    if not destination:

        show_ping_result("Please enter an IP address or hostname.")

        return



    ping_button.configure(state="disabled")

    ping_result.configure(state="normal")

    ping_result.delete("1.0", "end")

    ping_result.insert("1.0", "Running ping test...")

    ping_result.configure(state="disabled")



    def ping_worker():

        try:

            result = subprocess.run(

                ["ping", "-n", "4", "-w", "2000", destination],

                capture_output=True,

                text=True,

                errors="replace",

                timeout=15,

                creationflags=subprocess.CREATE_NO_WINDOW

            )



            output = result.stdout + result.stderr



            # Read packet statistics from Windows ping output

            packet_match = re.search(

                r"Sent\s*=\s*(\d+).*?"

                r"Received\s*=\s*(\d+).*?"

                r"Lost\s*=\s*(\d+)",

                output,

                re.IGNORECASE | re.DOTALL

            )



            average_match = re.search(

                r"Average\s*=\s*(\d+)\s*ms",

                output,

                re.IGNORECASE

            )



            if packet_match:

                sent = int(packet_match.group(1))

                received = int(packet_match.group(2))

                lost = int(packet_match.group(3))

                packet_loss = (lost / sent * 100) if sent else 0



                reachable = received > 0

                status = "REACHABLE" if reachable else "UNREACHABLE"

                average = (

                    f"{average_match.group(1)} ms"

                    if average_match else "Not available"

                )



                if not reachable:

                    interpretation = (

                        "The destination did not respond. "

                        "Check the address, connection, or firewall."

                    )

                elif packet_loss == 0:

                    interpretation = (

                        "The destination is reachable and no packet "

                        "loss was detected during this test."

                    )

                else:

                    interpretation = (

                        "The destination responded, but some packets "

                        "were lost. The connection may be unstable."

                    )



                message = (

                    "PING RESULT\n\n"

                    f"Destination: {destination}\n"

                    f"Status: {status}\n"

                    f"Average Response: {average}\n"

                    f"Packet Loss: {packet_loss:.0f}%\n\n"

                    "INTERPRETATION:\n"

                    f"{interpretation}"

                )

            else:

                message = (

                    f"PING RESULT\n\nDestination: {destination}\n"

                    "Status: TEST FAILED\n\n"

                    "INTERPRETATION:\n"

                    "The ping result could not be read. "

                    "Check the destination or network connection.\n\n"

                    f"Details:\n{output[:800]}"

                )



        except (OSError, subprocess.TimeoutExpired) as error:

            message = f"Ping test failed:\n{error}"



        app.after(0, lambda: show_ping_result(message))



    threading.Thread(target=ping_worker, daemon=True).start()





ping_button = ctk.CTkButton(

    ping_frame,

    text="Run Ping Test",

    height=40,

    command=run_ping

)

ping_button.configure(fg_color="#246BA4", hover_color="#1D5A8D",
                      corner_radius=9, font=("Arial", 14, "bold"), height=45)
ping_button.pack(fill="x", padx=20, pady=(0, 15))
ping_result_container.pack(fill="x", padx=20, pady=(0, 20))





def get_ip_configuration():

    # Existing setup code stays here



    def ip_worker():

        # Existing IP configuration code stays here

        pass



    threading.Thread(

        target=ip_worker,

        daemon=True

    ).start()





# =====================================

# MODULE 2 - IP CONFIGURATION

# =====================================

# Requires existing imports: customtkinter as ctk, socket, psutil,

# subprocess, threading, re; and existing app and network_page.



ip_frame = ctk.CTkFrame(network_cards_container, fg_color=CARD, corner_radius=14,
                        border_width=1, border_color=BORDER)
# Hidden until the IP CONFIGURATION heading is expanded.

ctk.CTkLabel(ip_frame, text="IP CONFIGURATION", font=("Arial", 19, "bold"),
             text_color="#F1F5F9").pack(anchor="w", padx=20, pady=(20, 4))
ctk.CTkLabel(ip_frame, text="View your device's network connection details",
             font=("Arial", 13), text_color=MUTED).pack(anchor="w", padx=20, pady=(0, 15))

# A compact two-column information grid replaces the oversized text box.
ip_details = ctk.CTkFrame(ip_frame, fg_color="transparent")
ip_details.pack(fill="x", padx=15, pady=(0, 12))
for col in range(2):
    ip_details.grid_columnconfigure(col, weight=1, uniform="ip_columns")

ip_value_labels = {}
ip_fields = ["Hostname", "Network Adapter", "Local IP Address",
             "Subnet Mask", "Default Gateway", "DNS Servers"]
for index, heading in enumerate(ip_fields):
    tile = ctk.CTkFrame(ip_details, fg_color="#172B42", corner_radius=10)
    tile.grid(row=index // 2, column=index % 2, sticky="nsew", padx=5, pady=5)
    ctk.CTkLabel(tile, text=heading.upper(), font=("Arial", 11, "bold"),
                 text_color=MUTED).pack(anchor="w", padx=13, pady=(12, 3))
    value = ctk.CTkLabel(tile, text="Not checked", font=("Arial", 14, "bold"),
                         text_color="#F1F5F9", anchor="w", justify="left",
                         wraplength=380)
    value.pack(fill="x", padx=13, pady=(0, 12))
    ip_value_labels[heading] = value

ip_guidance = ctk.CTkFrame(ip_frame, fg_color="#102239", corner_radius=10,
                           border_width=1, border_color="#2C4965")
ip_guidance.pack(fill="x", padx=20, pady=(0, 15))
ctk.CTkLabel(ip_guidance, text="NETWORK INTERPRETATION",
             font=("Arial", 13, "bold"), text_color=BLUE).pack(
                 anchor="w", padx=14, pady=(12, 5))
ip_interpretation = ctk.CTkLabel(
    ip_guidance, text="Click View IP Configuration to check your network settings.",
    font=("Arial", 12), text_color=MUTED, anchor="w", justify="left",
    wraplength=850)
ip_interpretation.pack(fill="x", padx=14, pady=(0, 13))


def show_ip_result(message):
    # Keep the original network detection worker; present its results as tiles.
    if message.startswith("Unable to retrieve"):
        for label in ip_value_labels.values():
            label.configure(text="Unavailable")
        ip_interpretation.configure(text=message, text_color=RED)
    else:
        for heading in ip_fields:
            match = re.search(r"^" + re.escape(heading) + r":\s*(.*)$",
                              message, flags=re.MULTILINE)
            ip_value_labels[heading].configure(
                text=match.group(1).strip() if match else "Not available")
        ip_interpretation.configure(
            text="The local IP identifies this device on the network. The subnet mask "
                 "defines its local network, the gateway connects to other networks, "
                 "and DNS servers resolve website names. If multiple adapters are "
                 "active, this may not be the internet-facing adapter.",
            text_color=MUTED)
    ip_button.configure(state="normal", text="Refresh IP Configuration")


def get_ip_configuration():

    ip_button.configure(state="disabled")

    ip_button.configure(text="Checking network...")
    ip_interpretation.configure(text="Retrieving network configuration...", text_color=BLUE)



    def ip_worker():

        try:

            hostname = socket.gethostname()

            result = subprocess.run(

                ["ipconfig", "/all"],

                capture_output=True,

                text=True,

                errors="replace",

                timeout=15,

                creationflags=subprocess.CREATE_NO_WINDOW

            )

            if result.returncode != 0:

                raise RuntimeError(result.stderr.strip() or "ipconfig failed")



            # Prefer an active adapter with a non-loopback IPv4 address.

            selected = None

            stats_by_name = psutil.net_if_stats()

            for name, addresses in psutil.net_if_addrs().items():

                stats = stats_by_name.get(name)

                if not stats or not stats.isup:

                    continue

                for address in addresses:

                    if address.family == socket.AF_INET and not address.address.startswith(("127.", "169.254.")):

                        selected = (name, address.address, address.netmask)

                        break

                if selected:

                    break



            if selected:

                adapter_name, local_ip, subnet = selected

            else:

                adapter_name = local_ip = subnet = "Not available"



            # Match the Windows ipconfig adapter block by the selected IPv4.

            blocks = re.split(

                r"(?=^[^\r\n]*adapter [^\r\n]+:\s*$)",

                result.stdout,

                flags=re.IGNORECASE | re.MULTILINE

            )

            block = next(

                (part for part in blocks if local_ip != "Not available" and

                 re.search(r"(?<!\d)" + re.escape(local_ip) + r"(?!\d)", part)),

                ""

            )



            def field_value(field):

                match = re.search(

                    rf"^\s*[^\r\n]*{re.escape(field)}[^\r\n:]*:\s*([^\r\n]*)",

                    block,

                    flags=re.IGNORECASE | re.MULTILINE

                )

                return match.group(1).strip() if match else ""



            gateway = field_value("Default Gateway") or "Not available"

            dns = field_value("DNS Servers")

            dns_servers = [dns] if dns else []



            # Windows may put additional DNS server addresses on the next lines.

            match = re.search(r"^\s*[^\r\n]*DNS Servers[^\r\n:]*:[^\r\n]*\r?\n", block,

                              flags=re.IGNORECASE | re.MULTILINE)

            if match:

                import ipaddress

                for line in block[match.end():].splitlines():

                    value = line.strip()

                    try:

                        ipaddress.ip_address(value.split("%", 1)[0])

                    except ValueError:

                        break

                    dns_servers.append(value)



            dns_text = ", ".join(dict.fromkeys(dns_servers)) or "Not available"

            message = (

                "IP CONFIGURATION RESULT\n\n"

                f"Hostname: {hostname}\n"

                f"Network Adapter: {adapter_name}\n"

                f"Local IP Address: {local_ip}\n"

                f"Subnet Mask: {subnet}\n"

                f"Default Gateway: {gateway}\n"

                f"DNS Servers: {dns_text}\n\n"

                "GUIDED INTERPRETATION:\n"

                "The hostname identifies your computer. The local IP identifies it "

                "on your network. The subnet mask describes the local network range. "

                "The default gateway connects to other networks, and DNS servers "

                "translate domain names into IP addresses.\n\n"

                "Note: If multiple adapters are active, the selected adapter may "

                "not be the one used for internet access."

            )

        except (OSError, subprocess.TimeoutExpired, RuntimeError) as error:

            message = f"Unable to retrieve IP configuration:\n{error}"

        app.after(0, lambda result_text=message: show_ip_result(result_text))



    threading.Thread(target=ip_worker, daemon=True).start()





ip_button = ctk.CTkButton(

    ip_frame,

    text="View IP Configuration",

    font=("Arial", 15, "bold"),

    height=45,

    corner_radius=10,

    fg_color="#246BA4",

    hover_color="#1D5A8D",

    command=get_ip_configuration

)

ip_button.pack(fill="x", padx=20, pady=(0, 20))





# =====================================

# MODULE 2 - DNS LOOKUP

# =====================================



dns_frame = ctk.CTkFrame(
    network_cards_container, fg_color=CARD, corner_radius=14,
    border_width=1, border_color=BORDER
)
# Hidden until the DNS card is clicked.

_dns_header = ctk.CTkFrame(dns_frame, fg_color="transparent")
_dns_header.pack(fill="x", padx=20, pady=(18, 6))
ctk.CTkLabel(
    _dns_header, text="◉  DNS LOOKUP", font=("Arial", 19, "bold"),
    text_color="#F1F5F9"
).pack(anchor="w")
ctk.CTkLabel(
    dns_frame, text="Resolve a website domain to its IPv4 / IPv6 addresses.",
    font=("Arial", 13), text_color=MUTED
).pack(anchor="w", padx=20, pady=(0, 18))

ctk.CTkLabel(
    dns_frame, text="DOMAIN NAME", font=("Arial", 12, "bold"),
    text_color=MUTED
).pack(anchor="w", padx=20, pady=(0, 7))

dns_entry = ctk.CTkEntry(
    dns_frame, placeholder_text="e.g. google.com", height=46,
    corner_radius=9, fg_color="#172B42", border_color="#35516E",
    text_color="#F1F5F9", font=("Arial", 14)
)
dns_entry.pack(fill="x", padx=20, pady=(0, 14))

# The button is declared before the callbacks; commands resolve on click.
def show_dns_result(message, domain="", addresses=None, failed=False):
    dns_result.configure(state="normal")
    dns_result.delete("1.0", "end")
    dns_result.insert("1.0", message)
    dns_result.configure(state="disabled")
    dns_domain_value.configure(text=domain or "—")
    dns_ip_value.configure(text=", ".join(addresses) if addresses else "—")
    dns_status.configure(
        text="Lookup failed" if failed else ("Lookup complete" if addresses else "Awaiting lookup"),
        text_color=RED if failed else (GREEN if addresses else MUTED)
    )
    dns_button.configure(state="normal")


def lookup_dns():
    domain = dns_entry.get().strip()
    if not domain:
        show_dns_result("Please enter a domain name.")
        return

    dns_button.configure(state="disabled")
    dns_status.configure(text="Looking up...", text_color=BLUE)
    dns_domain_value.configure(text=domain)
    dns_ip_value.configure(text="Checking...")
    dns_result.configure(state="normal")
    dns_result.delete("1.0", "end")
    dns_result.insert("1.0", "Looking up DNS information...")
    dns_result.configure(state="disabled")

    def dns_worker():
        try:
            results = socket.getaddrinfo(domain, None, type=socket.SOCK_STREAM)
            addresses = sorted({result[4][0] for result in results})
            message = (
                "DNS LOOKUP RESULT\n\n"
                f"Domain Name: {domain}\n"
                "Resolved IP Addresses:\n"
                + "\n".join(f"  - {address}" for address in addresses)
                + "\n\nGUIDED INTERPRETATION:\n"
                "DNS lookup was successful. The domain name was translated "
                "into one or more IP addresses. This means DNS resolution "
                "is working for this domain."
            )
            failed = False
        except socket.gaierror:
            addresses = []
            failed = True
            message = (
                "DNS LOOKUP FAILED\n\n"
                f"Domain Name: {domain}\n\n"
                "The domain could not be resolved.\n\n"
                "GUIDED INTERPRETATION:\n"
                "Check the spelling of the domain name, your network "
                "connection, and DNS settings."
            )
        except Exception as error:
            addresses = []
            failed = True
            message = f"DNS Lookup Error:\n{error}"
        app.after(0, lambda: show_dns_result(message, domain, addresses, failed))

    threading.Thread(target=dns_worker, daemon=True).start()


dns_button = ctk.CTkButton(
    dns_frame, text="⌕  Lookup DNS", font=("Arial", 15, "bold"),
    height=45, corner_radius=9, fg_color="#2563EB",
    hover_color="#1D4ED8", command=lookup_dns
)
dns_button.pack(fill="x", padx=20, pady=(0, 18))

_dns_panel = ctk.CTkFrame(
    dns_frame, fg_color="#102239", corner_radius=11,
    border_width=1, border_color="#2C4965"
)
_dns_panel.pack(fill="x", padx=20, pady=(0, 20))
_dns_top = ctk.CTkFrame(_dns_panel, fg_color="transparent")
_dns_top.pack(fill="x", padx=15, pady=(15, 12))
ctk.CTkLabel(_dns_top, text="DNS RESULTS", font=("Arial", 15, "bold")).pack(side="left")
dns_status = ctk.CTkLabel(
    _dns_top, text="Awaiting lookup", font=("Arial", 12), text_color=MUTED
)
dns_status.pack(side="right")

_dns_tiles = ctk.CTkFrame(_dns_panel, fg_color="transparent")
_dns_tiles.pack(fill="x", padx=11, pady=(0, 12))
_dns_tiles.grid_columnconfigure(0, weight=1, uniform="dns_tiles")
_dns_tiles.grid_columnconfigure(1, weight=1, uniform="dns_tiles")

def _dns_tile(column, heading):
    tile = ctk.CTkFrame(_dns_tiles, fg_color="#1A324B", corner_radius=9)
    tile.grid(row=0, column=column, sticky="nsew", padx=5)
    ctk.CTkLabel(tile, text=heading, font=("Arial", 11), text_color=MUTED).pack(
        anchor="w", padx=12, pady=(11, 3)
    )
    value = ctk.CTkLabel(
        tile, text="—", font=("Arial", 13, "bold"),
        text_color="#F1F5F9", justify="left", anchor="w", wraplength=360
    )
    value.pack(fill="x", padx=12, pady=(0, 12))
    return value

dns_domain_value = _dns_tile(0, "DOMAIN")
dns_ip_value = _dns_tile(1, "RESOLVED IP ADDRESSES")

ctk.CTkLabel(
    _dns_panel, text="DETAILS & GUIDED INTERPRETATION",
    font=("Arial", 12, "bold"), text_color=MUTED
).pack(anchor="w", padx=16, pady=(0, 7))
dns_result = ctk.CTkTextbox(
    _dns_panel, height=120, wrap="word", corner_radius=8,
    fg_color="#0B1B2D", border_width=1, border_color="#2C4965",
    font=("Arial", 13), text_color="#E2E8F0"
)
dns_result.pack(fill="x", padx=15, pady=(0, 15))
dns_result.insert("1.0", "Enter a domain name and click Lookup DNS.")
dns_result.configure(state="disabled")


# =====================================

# MODULE 2 - TRACEROUTE

# =====================================



trace_frame = ctk.CTkFrame(

    network_cards_container,

    corner_radius=12

)

# Initially hidden; opened by the Traceroute summary card.



ctk.CTkLabel(

    trace_frame,

    text="TRACEROUTE",

    font=("Arial", 19, "bold")

).pack(anchor="w", padx=15, pady=(15, 10))



ctk.CTkLabel(

    trace_frame,

    text="Enter an IP address or domain:",

    font=("Arial", 14)

).pack(anchor="w", padx=15, pady=(0, 5))



trace_entry = ctk.CTkEntry(

    trace_frame,

    placeholder_text="Example: google.com",

    height=40

)

trace_entry.pack(fill="x", padx=15, pady=(0, 10))



trace_result = ctk.CTkTextbox(

    trace_frame,

    height=280,

    wrap="word"

)

trace_result.pack(fill="x", padx=15, pady=10)



trace_result.insert(

    "1.0",

    "Enter a destination and click Run Traceroute."

)

trace_result.configure(state="disabled")





def show_trace_result(message):

    trace_result.configure(state="normal")

    trace_result.delete("1.0", "end")

    trace_result.insert("1.0", message)

    trace_result.configure(state="disabled")

    trace_button.configure(state="normal")





def run_traceroute():

    destination = trace_entry.get().strip()



    if not destination:

        show_trace_result("Please enter a destination.")

        return



    # Accept a hostname or IP, not command-line options.

    if (

        any(char.isspace() for char in destination)

        or destination.startswith("-")

        or destination.startswith("/")

    ):

        show_trace_result(

            "Please enter one valid IP address or domain name."

        )

        return



    trace_button.configure(state="disabled")



    trace_result.configure(state="normal")

    trace_result.delete("1.0", "end")

    trace_result.insert(

        "1.0",

        "Running traceroute...\n"

        "This may take some time."

    )

    trace_result.configure(state="disabled")



    def trace_worker():

        try:

            result = subprocess.run(

                [

                    "tracert",

                    "-d",

                    "-h", "12",

                    "-w", "1000",

                    destination

                ],

                capture_output=True,

                text=True,

                errors="replace",

                timeout=50,

                creationflags=subprocess.CREATE_NO_WINDOW

            )



            output = result.stdout.strip()



            if not output:

                output = (

                    result.stderr.strip()

                    or "No traceroute output was returned."

                )



            message = (

                "TRACEROUTE RESULT\n\n"

                f"Destination: {destination}\n\n"

                f"{output}\n\n"

                "GUIDED INTERPRETATION:\n"

                "Each numbered line represents a network hop "

                "between your computer and the destination.\n"

                "The response times show how long each hop took.\n"

                "An asterisk (*) means a router did not respond "

                "to that probe within the timeout. "

                "It does not always mean the connection failed.\n"

                "If the trace reaches the destination, "

                "the network path was successfully traced."

            )



        except subprocess.TimeoutExpired:

            message = (

                "TRACEROUTE TIMED OUT\n\n"

                "The operation took too long.\n\n"

                "GUIDED INTERPRETATION:\n"

                "Some routers may block traceroute requests, "

                "or the destination may be slow to respond."

            )



        except OSError as error:

            message = (

                "TRACEROUTE ERROR\n\n"

                f"{error}\n\n"

                "Check that you are using Windows "

                "and that tracert is available."

            )



        app.after(

            0,

            lambda result_text=message: show_trace_result(

                result_text

            )

        )



    threading.Thread(

        target=trace_worker,

        daemon=True

    ).start()





trace_button = ctk.CTkButton(

    trace_frame,

    text="Run Traceroute",

    font=("Arial", 15, "bold"),

    height=42,

    corner_radius=10,

    fg_color="#2563EB",

    hover_color="#1D4ED8",

    command=run_traceroute

)

trace_button.pack(fill="x", padx=15, pady=(10, 15))


# =====================================
# TWO-FINGER TOUCHPAD SCROLLING
# =====================================

    # Allow touchpad scrolling over Dashboard widgets

   


# Apply touchpad scrolling to Dashboard

# =====================================
# REDESIGNED HOME DASHBOARD
# =====================================

home_header = ctk.CTkFrame(
    dashboard_page,
    fg_color="transparent"
)

home_header.pack(
    fill="x",
    padx=12,
    pady=(16, 18)
)
psutil.cpu_percent(interval=None)

app.after(2000, update_cpu)

# =====================================
# REDESIGNED HOME DASHBOARD
# =====================================

home_header = ctk.CTkFrame(
    dashboard_page,
    fg_color="transparent"
)

home_header.pack(
    fill="x",
    padx=12,
    pady=(16, 18)
)
# Let the window render before reading resource values.
psutil.cpu_percent(interval=None)
app.after(100, refresh_home_dashboard)
app.after(100, update_cpu)
app.after(100, update_memory)
app.after(100, update_disk)
app.after(800, update_processes)
app.after(100, update_system_info)

app.mainloop()
