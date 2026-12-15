from skidl import *

# --- Nets ---
xin  = Net("XIN")
xout = Net("XOUT")
gnd  = Net("GND")

# --- Passive templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Load capacitors (Pierce network) ---
# 8 MHz crystal specified for ~15 pF load capacitance
c1 = C_0805(value="15pF")   # load cap at XIN
c2 = C_0805(value="15pF")   # load cap at XOUT

# --- Series damping resistor ---
# Damps fast edges / ringing on the clock input
r1 = R_0805(value="1k")

# --- Connections ---
# C1: XIN to GND
c1[1] += xin
c1[2] += gnd

# C2: XOUT to GND
c2[1] += xout
c2[2] += gnd

# R1: series damping between XIN and XOUT (in the crystal feedback path)
r1[1] += xin
r1[2] += xout

ERC()
