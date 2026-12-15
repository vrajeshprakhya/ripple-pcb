from skidl import *

# ------------------------------------------------------------------
# Nets (input/output/power/ground)
# ------------------------------------------------------------------
TC_plus  = Net("TC+")     # Thermocouple positive input
TC_minus = Net("TC-")     # Thermocouple negative input
vdd      = Net("VDD")     # 5 V supply
gnd      = Net("GND")     # Ground
vout     = Net("VOUT")    # Amplified output (5 mV/degC)

# ------------------------------------------------------------------
# Passive templates
# ------------------------------------------------------------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ------------------------------------------------------------------
# AD8495 - Precision K-type thermocouple amplifier with CJC
# ------------------------------------------------------------------
u1 = Part("test", "AD8495", footprint="test:AD8495")

u1[1] += TC_minus      # -IN : thermocouple negative input
u1[2] += NC            # REF : offset adjust (unused)
u1[3] += gnd           # -Vs : negative supply (GND for single supply)
u1[4] += NC            # NC  : no connect
u1[5] += u1[6]         # SENSE tied to OUT for normal operation
u1[6] += vout          # OUT : amplified output
u1[7] += vdd           # +Vs : positive supply (5 V)
u1[8] += TC_plus       # +IN : thermocouple positive input

# ------------------------------------------------------------------
# 100 nF decoupling capacitor between VDD and GND (close to IC)
# ------------------------------------------------------------------
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

ERC()
