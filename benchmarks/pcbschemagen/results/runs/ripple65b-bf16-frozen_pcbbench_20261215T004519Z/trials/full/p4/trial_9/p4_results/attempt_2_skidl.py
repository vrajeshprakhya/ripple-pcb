from skidl import *

# ============================================================
#  Isolated Current Sensing Front-End  (AMC1350 + Isolated DC/DC)
#  LINE_IN  (50 A line)  ->  ISNS_ISO  (0-3.3 V isolated output)
# ============================================================

# ---------------- Nets ----------------
line_in  = Net("LINE_IN")     # High-current line input (50 A)
isns_iso = Net("ISNS_ISO")    # Isolated analog output (0-3.3 V)
vdd_pri  = Net("VDD_PRI")     # Primary 3.3 V supply
gnd_pri  = Net("GND_PRI")     # Primary ground domain
vdd_sec  = Net("VDD_SEC")     # Isolated 3.3 V supply (secondary)
gnd_sec  = Net("GND_SEC")     # Secondary ground domain (isolated)

# ---------------- Templates ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------- Shunt resistor ----------------
# 1 mOhm shunt: 50 A * 1 mOhm = 50 mV differential, within AMC1350 range
r_shunt = R_0805(value="1m")

# ---------------- Isolated amplifier: AMC1350 ----------------
u1 = Part("test", "AMC1350", footprint="test:AMC1350")
u1[1] += vdd_pri    # VDD1  - primary supply
u1[2] += line_in    # INP   - sense + (line / supply side of shunt)
u1[3] += gnd_pri    # INN   - sense - (load side of shunt)
u1[4] += gnd_pri    # GND1  - primary ground
u1[5] += gnd_sec    # GND2  - secondary ground (isolated)
u1[6] += gnd_sec    # OUTN  - output - (single-ended ref -> GND2)
u1[7] += isn_s_iso  # OUTP  - output + -> ISNS_ISO
u1[8] += vdd_sec    # VDD2  - secondary supply (isolated 3.3 V)

# ---------------- Shunt connections ----------------
line_in    += r_shunt[1]   # LINE_IN -> shunt top
r_shunt[2] += gnd_pri      # shunt bottom -> primary ground

# ---------------- Isolated DC/DC: NXE1S0303MC ----------------
# 3.3 V primary in -> 3.3 V isolated secondary out (powers AMC1350 VDD2/GND2)
u2 = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
u2[1]  += gnd_pri     # -VIN   (primary negative)
u2[3]  += vdd_pri     # +VIN   (primary positive, 3.3 V)
u2[7]  += gnd_sec     # -VOUT  (secondary negative)
u2[8]  += vdd_sec     # +VOUT  (secondary positive, isolated 3.3 V)
u2[14] += NC          # NC pin

# ---------------- Decoupling capacitors (100 nF per IC supply pair) ----------------
# AMC1350 - primary side (VDD1 / GND1)
c1 = C_0805(value="100nF")
c1[1] += vdd_pri
c1[2] += gnd_pri

# AMC1350 - secondary side (VDD2 / GND2)
c2 = C_0805(value="100nF")
c2[1] += vdd_sec
c2[2] += gnd_sec

# NXE1S0303MC - primary side (+VIN / -VIN)
c3 = C_0805(value="100nF")
c3[1] += vdd_pri
c3[2] += gnd_pri

# NXE1S0303MC - secondary side (+VOUT / -VOUT)
c4 = C_0805(value="100nF")
c4[1] += vdd_sec
c4[2] += gnd_sec

ERC()
