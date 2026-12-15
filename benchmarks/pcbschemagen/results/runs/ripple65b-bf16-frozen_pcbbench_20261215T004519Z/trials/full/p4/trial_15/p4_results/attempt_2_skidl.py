from skidl import *

# ---------------------------------------------------------------
# Nets
# ---------------------------------------------------------------
line_in    = Net("LINE_IN")      # High-current line input (up to 50 A)
isns_iso   = Net("ISNS_ISO")     # Isolated analog output (0-3.3 V)
vdd_33     = Net("VDD_33")       # 3.3 V supply for the sensor
gnd        = Net("GND")          # Sensor / line-return ground
vref_sens  = Net("VREF_SENS")    # Internal VREF node (VDD/2)

# ---------------------------------------------------------------
# Decoupling: 100 nF between VDD and GND of the ACS37010
# ---------------------------------------------------------------
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")
c1[1] += vdd_33
c1[2] += gnd

# ---------------------------------------------------------------
# ACS37010 - Hall-effect current sensor with integrated
# isolated current path, isolation barrier and output amplifier
# ---------------------------------------------------------------
acs = Part("test", "ACS37010", footprint="test:ACS37010")
acs[1] += line_in        # IP+  - high-current line input
acs[4] += gnd            # IP-  - current return path
acs[5] += gnd            # GND
acs[6] += vref_sens      # VREF - midscale reference
acs[7] += isnS_iso       # VOUT - isolated analog output
acs[8] += vdd_33         # VDD  - 3.3 V supply

# ---------------------------------------------------------------
# VREF divider: 10k / 10k  ->  VREF = VDD/2 = 1.65 V
# (centers the analog output for bidirectional line current)
# ---------------------------------------------------------------
r1 = Part("test", "R", value="10k", footprint="test:R_0805")
r2 = Part("test", "R", value="10k", footprint="test:R_0805")
vdd_33    += r1[1]
r1[2]     += vref_sens
vref_sens += r2[1]
r2[2]     += gnd

ERC()
