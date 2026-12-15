from skidl import *

# ---- Nets ----
vin  = Net("VIN")
vout = Net("VOUT")
gnd  = Net("GND")

# ---- Templates ----
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---- IC: TLV1117-33 3.3V LDO ----
# Pin map (by number): 1=ADJ/GND, 2=OUTPUT_1, 3=INPUT, 4=OUTPUT_2
u1 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u1[1] += gnd      # ADJ/GND
u1[2] += vout     # OUTPUT_1
u1[3] += vin      # INPUT (VDD)
u1[4] += vout     # OUTPUT_2 (parallel output)

# ---- Input / IC decoupling cap: 100nF between VDD(INPUT) and GND ----
c1 = C_0805(value="100nF")
c1[1] += vin
c1[2] += gnd

# ---- Output bulk cap: 10uF between VOUT and GND ----
c2 = C_0805(value="10uF")
c2[1] += vout
c2[2] += gnd

# ---- Output HF bypass cap: 100nF between VOUT and GND ----
c3 = C_0805(value="100nF")
c3[1] += vout
c3[2] += gnd

ERC()
