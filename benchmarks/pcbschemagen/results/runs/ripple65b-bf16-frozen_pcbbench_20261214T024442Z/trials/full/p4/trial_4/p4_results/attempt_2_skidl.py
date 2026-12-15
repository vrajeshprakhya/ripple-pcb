from skidl import *

# ============================================================
# Nets
# ============================================================
line_in   = Net("LINE_IN")        # 50 A line current input
isns_iso  = Net("ISNS_ISO")       # isolated analog output (0-3.3 V)
vin_5v    = Net("VIN_5V")         # raw 5 V supply input
vdd_3v3   = Net("VDD_3V3")        # 3.3 V rail for the sensor
gnd       = Net("GND")            # system ground

# ============================================================
# 3.3 V LDO  (TLV1117-33)
# ============================================================
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[3] += vin_5v      # INPUT
ldo[1] += gnd         # ADJ/GND
ldo[2] += vdd_3v3     # OUTPUT_1 (3.3 V)
ldo[4] += NC          # OUTPUT_2 (unused)

# LDO input decoupling
c_ldo_in = Part("test", "C", value="100nF", footprint="test:C_0805")
c_ldo_in[1] += vin_5v
c_ldo_in[2] += gnd

# LDO output decoupling
c_ldo_out = Part("test", "C", value="10uF", footprint="test:C_0805")
c_ldo_out[1] += vdd_3v3
c_ldo_out[2] += gnd

# ============================================================
# Hall-effect isolated current sensor (ACS37010)
# Integrated isolation barrier + amplifier inside the chip.
# ============================================================
acs = Part("test", "ACS37010", footprint="test:ACS37010")
acs[1] += line_in     # IP+  - current path input
acs[4] += gnd         # IP-  - current path return
acs[5] += gnd         # GND
acs[6] += gnd         # VREF - tied to GND for unidirectional output
acs[7] += isn_s_iso   # VOUT - isolated analog output
acs[8] += vdd_3v3     # VDD  - 3.3 V supply

# Mandatory 100 nF decoupling for the IC (VDD <-> GND)
c_acs = Part("test", "C", value="100nF", footprint="test:C_0805")
c_acs[1] += vdd_3v3
c_acs[2] += gnd

# ============================================================
# Isolated analog output RC low-pass filter
# ============================================================
r_iso = Part("test", "R", value="10k", footprint="test:R_0805")
c_iso = Part("test", "C", value="100nF", footprint="test:C_0805")
acs[7] += r_iso[1]
r_iso[2] += isn_s_iso
c_iso[1] += isn_s_iso
c_iso[2] += gnd

ERC()
