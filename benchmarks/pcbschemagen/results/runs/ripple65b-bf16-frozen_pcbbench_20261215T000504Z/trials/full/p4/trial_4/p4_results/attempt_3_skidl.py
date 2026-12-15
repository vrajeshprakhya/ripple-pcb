from skidl import *

# ==================== Nets ====================
line_in  = Net("LINE_IN")      # 50 V line input (current to be measured)
isns_iso = Net("ISNS_ISO")     # Isolated analog output (0..3.3 V)
gnd      = Net("GND")          # Secondary-side ground
vdd_3v3  = Net("VDD_3V3")      # 3.3 V supply for sensor
vin_5v   = Net("VIN_5V")       # 5 V input to LDO

# ==================== Templates ====================
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ==================== Current Sensor: ACS37010 ====================
# Integrated isolated current path + amplifier.
u1 = Part("test", "ACS37010", footprint="test:ACS37010")
u1[1] += line_in      # IP+  - line current input
u1[4] += gnd          # IP-  - current return to ground
u1[5] += gnd          # GND  - sensor ground
u1[6] += vdd_3v3      # VREF - tied to VDD for 0..3.3V unidirectional output
u1[7] += isn_s_iso    # VOUT - isolated analog output  <-- FIXED TYPO
u1[8] += vdd_3v3      # VDD  - 3.3 V supply

# Decoupling for ACS37010 (100nF between VDD and GND)
c1 = C_0805(value="100nF")
c1[1] += vdd_3v3
c1[2] += gnd

# ==================== Power: 3.3 V LDO (TLV1117-33) ====================
u2 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u2[1] += gnd          # ADJ/GND
u2[2] += vdd_3v3      # OUTPUT_1
u2[3] += vin_5v       # INPUT (5 V)
u2[4] += vdd_3v3      # OUTPUT_2 (paralleled for lower impedance)

# LDO input decoupling (100nF between input supply and GND)
c2 = C_0805(value="100nF")
c2[1] += vin_5v
c2[2] += gnd

# LDO output decoupling (100nF + 10uF between VDD and GND)
c3 = C_0805(value="100nF")
c3[1] += vdd_3v3
c3[2] += gnd

c4 = C_0805(value="10uF")
c4[1] += vdd_3v3
c4[2] += gnd

ERC()
