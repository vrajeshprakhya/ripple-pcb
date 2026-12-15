from skidl import *

# --- Nets ---------------------------------------------------------------
vin    = Net("VIN")      # 400 V high-voltage bus input
outp   = Net("OUTP")     # isolated differential output (+)
outn   = Net("OUTN")     # isolated differential output (-)

vdd1   = Net("VDD1")     # primary-side supply (provided externally)
gnd_pri = Net("GND_PRI") # primary-side ground (isolated domain 1)
vdd2   = Net("VDD2")     # secondary-side supply (provided externally)
gnd_sec = Net("GND_SEC") # secondary-side ground (isolated domain 2)

# --- Passives -----------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Resistor divider: 400 V -> ~0.4 V sense at INP
r1 = R_0805(value="1M")   # top leg (VIN -> INP)
r2 = R_0805(value="1k")   # bottom leg (INP -> GND_PRI)

# 100 nF decoupling for each isolated supply domain
c1 = C_0805(value="100nF")  # VDD1 <-> GND_PRI
c2 = C_0805(value="100nF")  # VDD2 <-> GND_SEC

# --- Isolated amplifier (AMC1350) ---------------------------------------
u1 = Part("test", "AMC1350", footprint="test:AMC1350")
u1[1] += vdd1      # VDD1  primary-side supply
u1[2] += r1[2]     # INP   sense input (+)
u1[3] += gnd_pri   # INN   sense input (-) tied to primary ground
u1[4] += gnd_pri   # GND1  primary-side ground
u1[5] += gnd_sec   # GND2  secondary-side ground
u1[6] += outn      # OUTN  differential output (-)
u1[7] += outp      # OUTP  differential output (+)
u1[8] += vdd2      # VDD2  secondary-side supply

# --- Divider connections -------------------------------------------------
vin  += r1[1]              # VIN -> top of R1
r2[1] += u1[2]             # R2 top -> INP
r2[2] += gnd_pri           # R2 bottom -> primary ground

# --- Decoupling ----------------------------------------------------------
c1[1] += vdd1
c1[2] += gnd_pri
c2[1] += vdd2
c2[2] += gnd_sec

ERC()
