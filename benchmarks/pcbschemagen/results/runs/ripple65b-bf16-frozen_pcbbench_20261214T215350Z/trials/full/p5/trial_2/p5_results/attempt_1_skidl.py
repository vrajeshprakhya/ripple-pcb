from skidl import *

# --- Nets ---
vin  = Net("VIN")
vout = Net("VOUT")
vdd  = Net("VDD")   # not used by LDO (linear device), kept for clarity
gnd  = Net("GND")

# --- Templates for passives ---
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- IC: TLV1117-33 LDO ---
u1 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")

# Pin 3 = INPUT  -> VIN
u1[3] += vin
# Pin 1 = ADJ/GND -> GND (fixed 3.3V variant)
u1[1] += gnd
# Pins 2 & 4 = OUTPUT_1 / OUTPUT_2 -> VOUT (internally paralleled)
u1[2] += vout
u1[4] += vout

# --- Input decoupling: 100nF + 10uF from VIN to GND ---
c1 = C_0805(value="100nF")
c1[1] += vin
c1[2] += gnd

c3 = C_0805(value="10uF")
c3[1] += vin
c3[2] += gnd

# --- Output decoupling: 100nF + 10uF from VOUT to GND ---
c2 = C_0805(value="100nF")
c2[1] += vout
c2[2] += gnd

c4 = C_0805(value="10uF")
c4[1] += vout
c4[2] += gnd

ERC()
