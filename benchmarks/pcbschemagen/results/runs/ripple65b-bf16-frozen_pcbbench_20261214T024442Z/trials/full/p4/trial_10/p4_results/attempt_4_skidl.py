from skidl import *

# ---------------------------------------------------------------
# Nets (signals, power rails, ground domains)
# ---------------------------------------------------------------
line_in  = Net("LINE_IN")       # High-side line input carrying the measured current
isns_iso = Net("ISNS_ISO")      # Isolated analog output (3.3V domain)
vdd_3v3  = Net("VDD_3V3")       # 3.3V supply for the sensor secondary side

# Separate ground domains per the Isolation Domain Rule:
gnd_pri = Net("GND_PRI")        # Primary side ground (current path return)
gnd_sec = Net("GND_SEC")        # Secondary (isolated) side ground

# ---------------------------------------------------------------
# Passive templates
# ---------------------------------------------------------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------------------------------------------------------
# Hall-effect isolated current sensor (integrated isolation + amp)
# ---------------------------------------------------------------
u1 = Part("test", "ACS37010", footprint="test:ACS37010")

# Current path (primary side): line current flows IP+ -> internal isolation -> IP-
u1[1] += line_in                # IP+  -> LINE_IN
u1[4] += gnd_pri                # IP-  -> primary ground (current return)

# Secondary supply
u1[8] += vdd_3v3                # VDD
u1[5] += gnd_sec                # GND

# Isolated analog output
u1[7] += isn_s_iso              # VOUT -> ISNS_ISO

# Unused pin (VREF): mark NC (pin exists on the package)
u1[6] += NC

# ---------------------------------------------------------------
# Decoupling: 100nF between VDD and GND (required for every IC)
# ---------------------------------------------------------------
c1 = C_0805(value="100nF")
c1[1] += vdd_3v3
c1[2] += gnd_sec

# ---------------------------------------------------------------
# Output filter cap on the isolated analog output
# ---------------------------------------------------------------
c2 = C_0805(value="100nF")
c2[1] += isn_s_iso
c2[2] += gnd_sec

ERC()
