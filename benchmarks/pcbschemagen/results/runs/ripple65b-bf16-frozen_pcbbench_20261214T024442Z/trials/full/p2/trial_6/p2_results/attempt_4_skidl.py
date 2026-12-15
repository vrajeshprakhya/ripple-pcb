from skidl import *

# --- Nets ---
vin   = Net("VIN")
outp  = Net("OUTP")
outn  = Net("OUTN")
vdd1  = Net("VDD1")
gnd1  = Net("GND1")
vdd2  = Net("VDD2")
gnd2  = Net("GND2")

# --- Passive Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Resistor Divider ---
r1 = R_0805(value="1.2M")   # Top resistor: 400V -> node A
r2 = R_0805(value="1k")     # Bottom resistor: node A -> GND1

# --- Decoupling Capacitors ---
c1 = C_0805(value="100nF")  # VDD1 to GND1
c2 = C_0805(value="100nF")  # VDD2 to GND2

# --- Isolated Amplifier ---
u1 = Part("test", "AMC1350", footprint="test:AMC1350")

# --- Connections: Divider ---
vin  += r1[1]
r1[2] += r2[1]          # node A
r2[2] += gnd1

# --- Connections: AMC1350 Primary Side ---
r1[2] += u1[2]          # INP <- node A
u1[3] += gnd1           # INN -> GND1
u1[1] += vdd1           # VDD1
u1[4] += gnd1           # GND1

# --- Connections: AMC1350 Secondary Side ---
u1[5] += gnd2           # GND2
u1[6] += outn           # OUTN
u1[7] += outp           # OUTP
u1[8] += vdd2           # VDD2

# --- Decoupling Connections ---
c1[1] += vdd1
c1[2] += gnd1
c2[1] += vdd2
c2[2] += gnd2

ERC()
