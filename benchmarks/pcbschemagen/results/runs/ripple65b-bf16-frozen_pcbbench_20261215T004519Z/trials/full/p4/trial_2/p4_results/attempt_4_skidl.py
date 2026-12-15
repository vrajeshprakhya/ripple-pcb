from skidl import *

# ============================================================
#  Isolated current sense front-end
#  LINE_IN (up to 50 A) -> ISNS_ISO (0..3.3 V isolated analog)
# ============================================================

# ------------------------- Nets -----------------------------
line_in  = Net("LINE_IN")     # High-voltage-domain current input
isns_iso = Net("ISNS_ISO")    # Isolated analog output (0..3.3 V)

# Primary (high-voltage) domain
vdd_pri  = Net("VDD_PRI")     # 3.3 V referenced to LINE_IN domain
gnd_pri  = Net("GND_PRI")     # High-voltage-domain ground

# Secondary (isolated) domain
vdd_sec  = Net("VDD_SEC")     # Isolated 3.3 V from DC/DC
gnd_sec  = Net("GND_SEC")     # Isolated ground (never tied to GND_PRI)

# ------------------- Shunt resistor -------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
shunt  = R_0805(value="1m")

# ------------------- Isolated amplifier ---------------------
u1 = Part("test", "AMC1350", footprint="test:AMC1350")
u1[1] += vdd_pri      # VDD1  primary-side supply
u1[2] += shunt[1]     # INP   sense plus (line side of shunt)
u1[3] += shunt[2]     # INN   sense minus (ground side of shunt)
u1[4] += gnd_pri      # GND1  primary-side ground
u1[5] += gnd_sec      # GND2  secondary-side ground
u1[6] += gnd_sec      # OUTN  output minus (single-ended ref)
u1[7] += isn_s_iso    # OUTP  output plus -> ISNS_ISO
u1[8] += vdd_sec      # VDD2  secondary-side supply

# ------------------- Isolated DC/DC ------------------------
u2 = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
u2[1] += gnd_pri      # -VIN  primary negative
u2[3] += vdd_pri      # +VIN  primary positive
u2[7] += gnd_sec      # -VOUT secondary negative
u2[8] += vdd_sec      # +VOUT secondary positive
u2[14] += NC          # NC    no connect

# ------------------- Shunt in line path --------------------
line_in += shunt[1]
shunt[2] += gnd_pri

# ------------------- Decoupling capacitors -----------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Primary-side decoupling: VDD_PRI to GND_PRI
c1 = C_0805(value="100nF")
c1[1] += vdd_pri
c1[2] += gnd_pri

# Secondary-side decoupling: VDD_SEC to GND_SEC
c2 = C_0805(value="100nF")
c2[1] += vdd_sec
c2[2] += gnd_sec

ERC()
