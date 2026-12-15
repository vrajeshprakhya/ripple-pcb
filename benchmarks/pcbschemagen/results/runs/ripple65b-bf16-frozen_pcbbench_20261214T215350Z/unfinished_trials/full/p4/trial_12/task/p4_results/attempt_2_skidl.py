from skidl import *

# ==================== Nets ====================
line_in  = Net("LINE_IN")      # Input current path (50 A range)
isns_iso = Net("ISNS_ISO")     # Isolated analog output (0-3.3V)

# Primary (non-isolated) power domain
vdd_pri  = Net("VDD_PRI")      # 3.3V primary supply
gnd_pri  = Net("GND_PRI")      # Primary ground

# Secondary (isolated) power domain
vdd_sec  = Net("VDD_SEC")      # Isolated 3.3V
gnd_sec  = Net("GND_SEC")      # Isolated ground

# ==================== Isolated DC/DC (secondary supply) ====================
iso = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
iso[3]  += vdd_pri    # +VIN  (primary +3.3V)
iso[1]  += gnd_pri    # -VIN  (primary GND)
iso[8]  += vdd_sec    # +VOUT (isolated +3.3V)
iso[7]  += gnd_sec    # -VOUT (isolated GND)
iso[14] += NC         # NC

# Decoupling for isolated DC/DC - primary side
c_iso_pri = Part("test", "C", value="100nF", footprint="test:C_0805")
c_iso_pri[1] += vdd_pri
c_iso_pri[2] += gnd_pri

# Decoupling for isolated DC/DC - secondary side
c_iso_sec = Part("test", "C", value="100nF", footprint="test:C_0805")
c_iso_sec[1] += vdd_sec
c_iso_sec[2] += gnd_sec

# ==================== AMC1350 Isolated Amplifier ====================
u1 = Part("test", "AMC1350", footprint="test:AMC1350")
u1[1] += vdd_pri     # VDD1  - primary supply
u1[2] += line_in     # INP   - current path input (LINE_IN)
u1[3] += gnd_pri     # INN   - current path return (through internal shunt)
u1[4] += gnd_pri     # GND1  - primary ground
u1[5] += gnd_sec     # GND2  - secondary ground (isolated)
u1[6] += gnd_sec     # OUTN  - single-ended output reference
u1[7] += isn_s_iso   # OUTP  - isolated analog output -> ISNS_ISO
u1[8] += vdd_sec     # VDD2  - secondary supply

# Decoupling for AMC1350 - primary side
c_u1_pri = Part("test", "C", value="100nF", footprint="test:C_0805")
c_u1_pri[1] += vdd_pri
c_u1_pri[2] += gnd_pri

# Decoupling for AMC1350 - secondary side
c_u1_sec = Part("test", "C", value="100nF", footprint="test:C_0805")
c_u1_sec[1] += vdd_sec
c_u1_sec[2] += gnd_sec

ERC()
