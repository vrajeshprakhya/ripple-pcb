from skidl import *

# --- Nets ---
vinp = Net("VINP")
vin_n = Net("VINN")
vref = Net("VREF")
vdd  = Net("VDD")
gnd  = Net("GND")
vout = Net("VOUT")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Instrumentation Amplifier (INA333) ---
u1 = Part("test", "INA333", footprint="test:INA333")

# Differential inputs
u1[2] += vin_n          # IN-  (pin 2)
u1[3] += vinp           # IN+  (pin 3)

# Supplies
u1[4] += gnd            # V-   (pin 4)
u1[7] += vdd            # V+   (pin 7)

# Reference / midscale bias
u1[5] += vref           # REF  (pin 5)

# Output
u1[6] += vout           # OUT  (pin 6)

# --- Gain-setting resistor: G = 1 + 100k/Rg ; Rg = 1k -> G = 101 ---
rg = R_0805(value="1k")
u1[1] += rg[1]          # Rg terminal 1
u1[8] += rg[2]          # Rg terminal 2

# --- Decoupling: 100nF between VDD and GND ---
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

ERC()
