from skidl import *

# ===================== Nets =====================
vin   = Net("VIN")        # 400 V high-voltage bus input
vdd1  = Net("VDD1")       # Primary-side supply (external, ~5 V)
gnd1  = Net("GND1")       # Primary-side ground (external)
vdd2  = Net("VDD2")       # Secondary-side supply (external, 3.3 V)
gnd2  = Net("GND2")       # Secondary-side ground (external)
outp  = Net("OUTP")       # Isolated differential output +
outn  = Net("OUTN")       # Isolated differential output -
sense = Net("SENSE")      # Divider tap feeding INP

# ===================== Passive templates =====================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ===================== Voltage divider =====================
# 400 V -> ~248 mV tap (within AMC1350 +/-250 mV input window)
# ratio = 620 / (1e6 + 620) ~= 6.2e-4 ; 400V * 6.2e-4 ~= 0.248 V
r1 = R_0805(value="1M")
r2 = R_0805(value="620")

vin   += r1[1]            # VIN -> top of divider
r1[2] += sense            # divider tap
sense += r2[1]            # tap -> bottom of divider
r2[2] += gnd1             # bottom of divider -> GND1 (also INN)

# ===================== AMC1350 isolated amplifier =====================
u1 = Part("test", "AMC1350", footprint="test:AMC1350")
u1[1] += vdd1             # VDD1  (primary supply)
u1[2] += sense            # INP   (divider tap)
u1[3] += gnd1             # INN   (primary ground reference)
u1[4] += gnd1             # GND1  (primary ground)
u1[5] += gnd2             # GND2  (secondary ground)
u1[6] += outn             # OUTN  (differential output -)
u1[7] += outp             # OUTP  (differential output +)
u1[8] += vdd2             # VDD2  (secondary supply, 3.3 V)

# ===================== Decoupling =====================
c1 = C_0805(value="100nF")
c1[1] += vdd1
c1[2] += gnd1

c2 = C_0805(value="100nF")
c2[1] += vdd2
c2[2] += gnd2

ERC()
