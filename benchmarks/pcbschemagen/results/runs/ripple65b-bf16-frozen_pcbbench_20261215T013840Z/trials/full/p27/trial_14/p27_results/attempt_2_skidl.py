from skidl import *

# ===================== Nets =====================
ip_plus  = Net("IP+")
ip_minus = Net("IP-")
vdd      = Net("VDD")
gnd      = Net("GND")
vref     = Net("VREF")
isense   = Net("ISENSE")

# ===================== IC: INA240A1 =====================
# Bidirectional current-sense amplifier (SOIC-8)
u1 = Part("test", "INA240A1", footprint="test:INA240A1")
u1[1] += ip_minus   # IN-  (load side of shunt)
u1[2] += gnd        # GND
u1[3] += vref       # REF2 (reference input)
u1[4] += gnd        # GND
u1[5] += isense     # OUT  (amplified sense signal)
u1[6] += vdd        # V+   (3.3 V supply)
u1[7] += vref       # REF1 (reference input)
u1[8] += ip_plus    # IN+  (supply side of shunt)

# ===================== Templates =====================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ===================== Shunt Resistor =====================
# Sense element between sense_plus (IP+) and sense_minus (IP-)
r_shunt = R_0805(value="1")
r_shunt[1] += ip_plus
r_shunt[2] += ip_minus

# ===================== IC Decoupling =====================
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

# ===================== Input Filtering (RC low-pass) =====================
# IP+ path
r_f1 = R_0805(value="100")
c_f1 = C_0805(value="100nF")
ip_plus += r_f1[1]
r_f1[2] += u1[8]
c_f1[1] += u1[8]
c_f1[2] += gnd

# IP- path
r_f2 = R_0805(value="100")
c_f2 = C_0805(value="100nF")
ip_minus += r_f2[1]
r_f2[2] += u1[1]
c_f2[1] += u1[1]
c_f2[2] += gnd

# ===================== VREF Biasing (VDD/2 = 1.65 V) =====================
r_ref1 = R_0805(value="10k")
r_ref2 = R_0805(value="10k")
c_ref  = C_0805(value="100nF")

vdd += r_ref1[1]
r_ref1[2] += vref
vref += r_ref2[1]
r_ref2[2] += gnd
c_ref[1] += vref
c_ref[2] += gnd

ERC()
