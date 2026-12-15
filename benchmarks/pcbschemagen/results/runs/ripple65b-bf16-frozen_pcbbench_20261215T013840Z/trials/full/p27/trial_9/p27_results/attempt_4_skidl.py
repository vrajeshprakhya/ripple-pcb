from skidl import *

# ---------------- Nets ----------------
ip_p    = Net("IP+")
ip_m    = Net("IP-")
vdd     = Net("VDD")
gnd     = Net("GND")
vref    = Net("VREF")
isense  = Net("ISENSE")

# Filtered internal sense nodes (these feed the INA240A1 sense pins)
ip_p_f  = Net("IP+_F")
ip_m_f  = Net("IP-_F")

# ---------------- Templates ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------- INA240A1 current sense amplifier ----------------
u1 = Part("test", "INA240A1", footprint="test:INA240A1")
u1[1] += ip_m_f    # IN-  (sense_minus)
u1[2] += gnd       # GND
u1[3] += vref      # REF2 (output reference low)
u1[4] += gnd       # GND
u1[5] += isense    # OUT
u1[6] += vdd       # V+   (2.7V to 5.5V supply)
u1[7] += vref      # REF1 (output reference high)
u1[8] += ip_p_f    # IN+  (sense_plus)

# ---------------- Shunt resistor between the two sense pins ----------------
r3 = R_0805(value="1")
r3[1] += ip_p_f    # Shunt high side -> u1[8] (sense_plus)
r3[2] += ip_m_f    # Shunt low side  -> u1[1] (sense_minus)

# ---------------- Input RC filter (series R + differential C) ----------------
r1 = R_0805(value="10k")
r1[1] += ip_p
r1[2] += ip_p_f

r2 = R_0805(value="10k")
r2[1] += ip_m
r2[2] += ip_m_f

# Differential filter capacitor across the shunt
c1 = C_0805(value="100nF")
c1[1] += ip_p_f
c1[2] += ip_m_f

# ---------------- Power decoupling ----------------
c2 = C_0805(value="100nF")
c2[1] += vdd
c2[2] += gnd

# ---------------- VREF filter ----------------
c3 = C_0805(value="100nF")
c3[1] += vref
c3[2] += gnd

ERC()
