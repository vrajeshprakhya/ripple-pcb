from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
line_in   = Net("LINE_IN")     # High-current input from the line
isns_iso  = Net("ISNS_ISO")    # Isolated analog output
vin       = Net("VIN")         # Raw input supply to LDO
vdd_33    = Net("VDD_33")      # Regulated 3.3 V rail
gnd       = Net("GND")         # System ground

# ------------------------------------------------------------------
# 3.3 V LDO (TLV1117-33)
# ------------------------------------------------------------------
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[3] += vin                  # INPUT
ldo[1] += gnd                  # ADJ/GND
ldo[2] += vdd_33               # OUTPUT_1
ldo[4] += vdd_33               # OUTPUT_2 (thermal-pad output tie)

# LDO input decoupling
c_ldo_in = Part("test", "C", value="100nF", footprint="test:C_0805")
c_ldo_in[1] += vin
c_ldo_in[2] += gnd

# LDO output decoupling (also serves as ACS37010 supply decoupling)
c_ldo_out = Part("test", "C", value="100nF", footprint="test:C_0805")
c_ldo_out[1] += vdd_33
c_ldo_out[2] += gnd

# ------------------------------------------------------------------
# ACS37010 - Hall-effect isolated current sensor
# ------------------------------------------------------------------
acs = Part("test", "ACS37010", footprint="test:ACS37010")
acs[1] += line_in              # IP+  : line current high side
acs[4] += gnd                  # IP-  : current return
acs[8] += vdd_33               # VDD  : 3.3 V supply
acs[5] += gnd                  # GND  : sensor ground
acs[7] += isn_s_iso            # VOUT : isolated analog output
acs[6] += NC                   # VREF : unused (floating = internal ref)

# ACS37010 supply decoupling (VDD <-> GND)
c_acs = Part("test", "C", value="100nF", footprint="test:C_0805")
c_acs[1] += vdd_33
c_acs[2] += gnd

ERC()
