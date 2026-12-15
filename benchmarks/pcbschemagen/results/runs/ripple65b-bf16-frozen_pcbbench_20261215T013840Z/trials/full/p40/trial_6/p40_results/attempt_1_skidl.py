from skidl import *

# Define nets (power rails and signals)
vdd1    = Net("VDD1")
gnd1    = Net("GND1")
vdd2    = Net("VDD2")
gnd2    = Net("GND2")

mosi_in = Net("MOSI_IN")
sclk_in = Net("SCLK_IN")
cs_in   = Net("CS_IN")
miso_in = Net("MISO_IN")

mosi_iso = Net("MOSI_ISO")
sclk_iso = Net("SCLK_ISO")
cs_iso   = Net("CS_ISO")
miso_iso = Net("MISO_ISO")

# Instantiate ISO7741 ICs
u1 = Part("test", "ISO7741", footprint="test:ISO7741")
u2 = Part("test", "ISO7741", footprint="test:ISO7741")

# --- U1: Forward channels (side 1 -> side 2) ---
u1[1]  += vdd1          # Vcc1
u1[8]  += gnd1          # GND1
u1[16] += vdd2          # Vcc2
u1[9]  += gnd2          # GND2

u1[2] += mosi_in        # INA
u1[3] += sclk_in        # INB
u1[4] += cs_in          # INC

u1[15] += mosi_iso      # OUTA
u1[14] += sclk_iso      # OUTB
u1[13] += cs_iso        # OUTC

# Unused pins on U1
u1[5]  += NC
u1[6]  += NC
u1[7]  += NC
u1[10] += NC
u1[11] += NC
u1[12] += NC

# --- U2: Reverse channel (side 2 -> side 1) ---
# Swap power pins: side 1 of U2 is VDD2/GND2, side 2 is VDD1/GND1
u2[1]  += vdd2          # Vcc1 (now VDD2)
u2[8]  += gnd2          # GND1 (now GND2)
u2[16] += vdd1          # Vcc2 (now VDD1)
u2[9]  += gnd1          # GND2 (now GND1)

u2[2]  += miso_in       # INA (input on side 2)
u2[15] += miso_iso      # OUTA (output on side 1)

# Unused pins on U2
u2[3]  += NC
u2[4]  += NC
u2[5]  += NC
u2[6]  += NC
u2[7]  += NC
u2[10] += NC
u2[11] += NC
u2[12] += NC
u2[13] += NC
u2[14] += NC

# --- Decoupling capacitors (100nF) ---
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")
c2 = C_0805(value="100nF")
c3 = C_0805(value="100nF")
c4 = C_0805(value="100nF")

# U1 side 1 (VDD1-GND1)
c1[1] += u1[1]
c1[2] += u1[8]

# U1 side 2 (VDD2-GND2)
c2[1] += u1[16]
c2[2] += u1[9]

# U2 side 1 (VDD2-GND2)
c3[1] += u2[1]
c3[2] += u2[8]

# U2 side 2 (VDD1-GND1)
c4[1] += u2[16]
c4[2] += u2[9]

ERC()
