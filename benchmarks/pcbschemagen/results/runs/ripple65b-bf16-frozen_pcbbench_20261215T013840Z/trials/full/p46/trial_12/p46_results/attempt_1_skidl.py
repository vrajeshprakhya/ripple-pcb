from skidl import *

# ============================================================
# Nets — Primary domain
# ============================================================
vdd    = Net("VDD")        # 3.3V primary supply (input)
gnd    = Net("GND")        # Primary ground (input)
txd    = Net("TXD")        # CAN TX from controller (input)
rxd    = Net("RXD")        # CAN RX to controller (input)

# ============================================================
# Nets — Secondary (isolated) domain
# ============================================================
canh   = Net("CANH")       # CAN high bus (output)
canl   = Net("CANL")       # CAN low bus (output)
vdd_iso = Net("VDD_ISO")   # Isolated 3.3V rail (from DC-DC)
gnd_iso = Net("GND_ISO")   # Isolated ground reference

# ============================================================
# Passives
# ============================================================
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# ICs
# ============================================================
u1 = Part("test", "ISO7741",     footprint="test:ISO7741")
u2 = Part("test", "SN65HVD230",  footprint="test:SN65HVD230")
u3 = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")

# ============================================================
# ISO7741 — digital isolator (side 1 = primary, side 2 = secondary)
# ============================================================
u1[1]  += vdd        # Vcc1  — primary 3.3V
u1[2]  += txd        # INA   — TXD from controller
u1[3]  += u2[4]      # INB   — RXD from transceiver (R pin)
u1[4]  += NC         # INC   — unused
u1[5]  += NC         # IND   — unused
u1[6]  += NC         # INE   — unused
u1[7]  += NC         # INF   — unused
u1[8]  += gnd        # GND1  — primary ground
u1[9]  += gnd_iso    # GND2  — isolated ground
u1[10] += NC         # OUTF  — unused
u1[11] += NC         # OUTE  — unused
u1[12] += NC         # OUTD  — unused
u1[13] += NC         # OUTC  — unused
u1[14] += rxd        # OUTB  — RXD to controller
u1[15] += u2[1]      # OUTA  — TXD into transceiver (D pin)
u1[16] += vdd_iso    # Vcc2  — isolated 3.3V

# ============================================================
# SN65HVD230 — CAN transceiver (secondary side)
# ============================================================
u2[1] += u1[15]      # D     — TXD from isolator
u2[2] += gnd_iso     # GND   — isolated ground
u2[3] += vdd_iso     # VCC   — isolated 3.3V
u2[4] += u1[3]       # R     — RXD to isolator
u2[5] += NC          # VREF  — not used
u2[6] += canl        # CANL  — bus low (output)
u2[7] += canh        # CANH  — bus high (output)
u2[8] += gnd_iso     # RS    — tied to GND = high-speed mode

# ============================================================
# NXE1S0303MC — isolated DC-DC (3.3V -> 3.3V)
# ============================================================
u3[1]  += gnd        # -VIN  — primary negative
u3[3]  += vdd        # +VIN  — primary positive 3.3V
u3[7]  += gnd_iso    # -VOUT — secondary negative (isolated GND)
u3[8]  += vdd_iso    # +VOUT — secondary positive 3.3V
u3[14] += NC         # NC

# ============================================================
# Decoupling capacitors (100nF at every IC supply pair)
# ============================================================
c1 = C_0805(value="100nF")   # ISO7741 side 1 (Vcc1/GND1)
c1[1] += vdd
c1[2] += gnd

c2 = C_0805(value="100nF")   # ISO7741 side 2 (Vcc2/GND2)
c2[1] += vdd_iso
c2[2] += gnd_iso

c3 = C_0805(value="100nF")   # SN65HVD230 (VCC/GND)
c3[1] += vdd_iso
c3[2] += gnd_iso

c4 = C_0805(value="100nF")   # DC-DC input (primary side)
c4[1] += vdd
c4[2] += gnd

c5 = C_0805(value="100nF")   # DC-DC output (secondary side)
c5[1] += vdd_iso
c5[2] += gnd_iso

ERC()
