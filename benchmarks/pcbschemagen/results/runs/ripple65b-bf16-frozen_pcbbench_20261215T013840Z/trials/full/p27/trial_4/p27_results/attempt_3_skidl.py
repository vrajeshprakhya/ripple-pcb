from skidl import *

# ============================================================
# Nets
# ============================================================
ip_plus   = Net("IP+")        # Shunt supply-side sense input
ip_minus  = Net("IP-")        # Shunt load-side sense input
vdd       = Net("VDD")        # 3.3 V supply
gnd       = Net("GND")        # Ground
vref      = Net("VREF")       # Reference / output bias (typically VDD/2)
isense    = Net("ISENSE")     # Output node

# Internal filtered sense nodes
ip_plus_f  = Net("IP_PLUS_F")
ip_minus_f = Net("IP_MINUS_F")

# ============================================================
# Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# Output series resistor (defined before use)
# ============================================================
r_out = R_0805(value="100")

# ============================================================
# Input filtering: series R + differential C
# ============================================================
r_ip   = R_0805(value="100")   # IP+ series resistor
r_in   = R_0805(value="100")   # IP- series resistor

ip_plus  += r_ip[1]
r_ip[2]  += ip_plus_f

ip_minus += r_in[1]
r_in[2]  += ip_minus_f

# Differential input capacitor (common-mode noise rejection)
c_diff = C_0805(value="100nF")
c_diff[1] += ip_plus_f
c_diff[2] += ip_minus_f

# ============================================================
# Shunt resistor between the two sense inputs (the measured
# current path element). 1 ohm, 0805.
# ============================================================
r_shunt = R_0805(value="1")
r_shunt[1] += ip_plus_f
r_shunt[2] += ip_minus_f

# ============================================================
# INA240A1 bidirectional current sense amplifier
#   Pin 1 = IN-   Pin 2 = GND   Pin 3 = REF2
#   Pin 4 = GND   Pin 5 = OUT   Pin 6 = V+
#   Pin 7 = REF1  Pin 8 = IN+
# ============================================================
u1 = Part("test", "INA240A1", footprint="test:INA240A1")
u1[1] += ip_minus_f   # IN-  (load side of shunt)
u1[2] += gnd          # GND
u1[3] += vref         # REF2 (output bias reference)
u1[4] += gnd          # GND
u1[5] += r_out[1]     # OUT -> series output resistor
u1[6] += vdd          # V+   (3.3 V supply)
u1[7] += vref         # REF1 (output bias reference)
u1[8] += ip_plus_f    # IN+  (supply side of shunt)

# ============================================================
# Power decoupling (mandatory 100 nF per IC)
# ============================================================
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

# ============================================================
# Output filtering: series R + shunt C to GND
# ============================================================
r_out[2] += isense

c_out = C_0805(value="10nF")
c_out[1] += isense
c_out[2] += gnd

ERC()
