from skidl import *

# ---- Nets ----
ip_plus  = Net("IP+")
ip_minus = Net("IP-")
vdd      = Net("VDD")
gnd      = Net("GND")
vref     = Net("VREF")
isense   = Net("ISENSE")

# Filtered input nodes
ip_plus_f  = Net("IP+_FILT")
ip_minus_f = Net("IP-_FILT")

# ---- Current sense amplifier ----
u1 = Part("test", "INA240A1", footprint="test:INA240A1")
u1[1] += ip_minus_f   # IN-  (load side of shunt)
u1[2] += gnd          # GND
u1[3] += gnd          # REF2
u1[4] += gnd          # GND
u1[5] += isense       # OUT
u1[6] += vdd          # V+
u1[7] += vref         # REF1
u1[8] += ip_plus_f    # IN+  (supply side of shunt)

# ---- Passive templates ----
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---- Shunt resistor between sense_plus (IP+) and sense_minus (IP-) ----
rshunt = R_0805(value="1")
rshunt[1] += ip_plus
rshunt[2] += ip_minus

# ---- Input filter for IP+ ----
r1 = R_0805(value="10k")
r1[1] += ip_plus
r1[2] += ip_plus_f

c1 = C_0805(value="100nF")
c1[1] += ip_plus_f
c1[2] += gnd

# ---- Input filter for IP- ----
r2 = R_0805(value="10k")
r2[1] += ip_minus
r2[2] += ip_minus_f

c2 = C_0805(value="100nF")
c2[1] += ip_minus_f
c2[2] += gnd

# ---- VREF bias: VDD/2 = 1.65 V ----
r3 = R_0805(value="10k")
r3[1] += vdd
r3[2] += vref

r4 = R_0805(value="10k")
r4[1] += vref
r4[2] += gnd

c3 = C_0805(value="100nF")
c3[1] += vref
c3[2] += gnd

# ---- IC decoupling ----
c4 = C_0805(value="100nF")
c4[1] += vdd
c4[2] += gnd

ERC()
