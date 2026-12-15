from skidl import *

# ============================================================
#  Bidirectional Shunt Current Sense Amplifier  (INA240A1)
# ============================================================

# ---------------- Nets ----------------
ip_pos = Net("IP+")          # Shunt supply-side input
ip_neg = Net("IP-")          # Shunt load-side input
vdd    = Net("VDD")          # 3.3 V supply
gnd    = Net("GND")          # Ground
vref   = Net("VREF")         # Reference bias input
isense = Net("ISENSE")       # Amplifier output

# Internal filter nodes
nfilt_p = Net("NFILT_P")
nfilt_n = Net("NFILT_N")

# ---------------- Templates ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------- IC: INA240A1 ----------------
u1 = Part("test", "INA240A1", footprint="test:INA240A1")

# Pin 1  = IN-  (load side of shunt)
u1[1] += nfilt_n
# Pin 2  = GND
u1[2] += gnd
# Pin 3  = REF2 (reference 2 voltage input)
u1[3] += vref
# Pin 4  = GND
u1[4] += gnd
# Pin 5  = OUT  (amplifier output)
u1[5] += isense
# Pin 6  = V+   (power supply)
u1[6] += vdd
# Pin 7  = REF1 (reference 1 voltage input)
u1[7] += vref
# Pin 8  = IN+  (supply side of shunt)
u1[8] += nfilt_p

# ---------------- Shunt resistor between sense_plus and sense_minus ----------------
# This is the current-sense element whose differential voltage is amplified.
r3 = R_0805(value="1k")
r3[1] += ip_pos
r3[2] += ip_neg

# ---------------- Input filtering: differential RC low-pass ----------------
# Series resistors on each input leg (tapped off each side of the shunt)
r1 = R_0805(value="1k")      # IP+ -> NFILT_P
r1[1] += ip_pos
r1[2] += nfilt_p

r2 = R_0805(value="1k")      # IP- -> NFILT_N
r2[1] += ip_neg
r2[2] += nfilt_n

# Differential capacitor between the two filtered nodes
c1 = C_0805(value="100nF")
c1[1] += nfilt_p
c1[2] += nfilt_n

# ---------------- Decoupling for INA240A1 ----------------
c2 = C_0805(value="100nF")   # VDD -> GND, close to IC pins 6 / 2 / 4
c2[1] += vdd
c2[2] += gnd

ERC()
