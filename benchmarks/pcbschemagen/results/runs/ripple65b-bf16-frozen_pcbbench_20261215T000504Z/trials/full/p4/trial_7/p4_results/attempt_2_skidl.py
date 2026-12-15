from skidl import *

# ---------------- Nets ----------------
line_in    = Net("LINE_IN")      # 50 A line current input
isn_s_iso  = Net("ISNS_ISO")     # Isolated analog output (0-3.3V)
gnd        = Net("GND")          # System ground
vin_5v     = Net("VIN_5V")       # External 5V supply
vdd_33     = Net("VDD_33")       # Regulated 3.3V rail

# ---------------- ICs ----------------
u1 = Part("test", "ACS37010", footprint="test:ACS37010")   # Hall current sensor
u2 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")  # 3.3V LDO

# ---------------- Passives ----------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# ---------------- ACS37010 : Hall-effect isolated current sensor ----------------
# Pin 1 = IP+  -> LINE_IN (50A current path in)
# Pin 4 = IP-  -> GND     (current path return)
# Pin 5 = GND  -> GND
# Pin 6 = VREF -> GND     (unidirectional mode: 0A -> 0V output)
# Pin 7 = VOUT -> ISNS_ISO (isolated analog output)
# Pin 8 = VDD  -> VDD_33
u1[1] += line_in
u1[4] += gnd
u1[5] += gnd
u1[6] += gnd
u1[7] += isn_s_iso
u1[8] += vdd_33

# Decoupling for ACS37010 (100nF VDD-GND)
c1 = C_0805(value="100nF")
c1[1] += vdd_33
c1[2] += gnd

# ---------------- TLV1117-33 : 3.3V LDO ----------------
# Pin 1 = ADJ/GND -> GND
# Pin 2 = OUTPUT_1 -> VDD_33
# Pin 3 = INPUT   -> VIN_5V
# Pin 4 = OUTPUT_2 -> VDD_33 (parallels pin 2)
u2[1] += gnd
u2[2] += vdd_33
u2[3] += vin_5v
u2[4] += vdd_33

# Decoupling for TLV1117-33 (100nF input, 100nF + 10uF output)
c2 = C_0805(value="100nF")
c2[1] += vin_5v
c2[2] += gnd

c3 = C_0805(value="100nF")
c3[1] += vdd_33
c3[2] += gnd

c4 = C_0805(value="10uF")
c4[1] += vdd_33
c4[2] += gnd

ERC()
