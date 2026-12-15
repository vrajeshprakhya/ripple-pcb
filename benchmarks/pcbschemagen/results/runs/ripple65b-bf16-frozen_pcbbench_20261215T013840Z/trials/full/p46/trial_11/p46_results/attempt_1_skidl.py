from skidl import *

# ============================================================
# Nets
# ============================================================
# Primary (host) domain
vdd    = Net("VDD")
gnd    = Net("GND")
txd    = Net("TXD")
rxd    = Net("RXD")

# Secondary (isolated) domain
vdd_sec = Net("VDD_SEC")
gnd_sec = Net("GND_SEC")

# Internal isolated signal nets
txd_sec = Net("TXD_SEC")
rxd_sec = Net("RXD_SEC")

# Output bus
canh = Net("CANH")
canl = Net("CANL")

# ============================================================
# Templates
# ============================================================
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# Isolated DC-DC: NXE1S0303MC  (3.3V -> 3.3V, 1W)
# ============================================================
dc1 = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
dc1[1]  += gnd        # -VIN  (primary negative)
dc1[3]  += vdd        # +VIN  (primary positive)
dc1[7]  += gnd_sec    # -VOUT (secondary negative)
dc1[8]  += vdd_sec    # +VOUT (secondary positive)
dc1[14] += NC         # NC

# Decoupling: primary side of DC-DC
c_dc_pri = C_0805(value="100nF")
c_dc_pri[1] += vdd
c_dc_pri[2] += gnd

# Decoupling: secondary side of DC-DC
c_dc_sec = C_0805(value="100nF")
c_dc_sec[1] += vdd_sec
c_dc_sec[2] += gnd_sec

# ============================================================
# ISO7741 #1 : TXD (primary) -> TXD_SEC (secondary)
# ============================================================
iso1 = Part("test", "ISO7741", footprint="test:ISO7741")
iso1[1]  += vdd        # Vcc1
iso1[2]  += txd        # INA  (primary input)
iso1[8]  += gnd        # GND1
iso1[9]  += gnd_sec    # GND2
iso1[15] += txd_sec    # OUTA (secondary output)
iso1[16] += vdd_sec    # Vcc2

# Unused ISO7741#1 pins
iso1[3]  += NC         # INB
iso1[4]  += NC         # INC
iso1[5]  += NC         # IND
iso1[6]  += NC         # INE
iso1[7]  += NC         # INF
iso1[10] += NC         # OUTF
iso1[11] += NC         # OUTE
iso1[12] += NC         # OUTD
iso1[13] += NC         # OUTC
iso1[14] += NC         # OUTB

# Decoupling for ISO7741 #1 (primary side)
c_iso1_pri = C_0805(value="100nF")
c_iso1_pri[1] += vdd
c_iso1_pri[2] += gnd

# Decoupling for ISO7741 #1 (secondary side)
c_iso1_sec = C_0805(value="100nF")
c_iso1_sec[1] += vdd_sec
c_iso1_sec[2] += gnd_sec

# ============================================================
# ISO7741 #2 : RXD_SEC (secondary) -> RXD (primary)
# ============================================================
iso2 = Part("test", "ISO7741", footprint="test:ISO7741")
iso2[1]  += vdd_sec    # Vcc1 (secondary supply)
iso2[2]  += rxd_sec    # INA  (secondary input)
iso2[8]  += gnd_sec    # GND1
iso2[9]  += gnd        # GND2
iso2[15] += rxd        # OUTA (primary output)
iso2[16] += vdd        # Vcc2 (primary supply)

# Unused ISO7741#2 pins
iso2[3]  += NC         # INB
iso2[4]  += NC         # INC
iso2[5]  += NC         # IND
iso2[6]  += NC         # INE
iso2[7]  += NC         # INF
iso2[10] += NC         # OUTF
iso2[11] += NC         # OUTE
iso2[12] += NC         # OUTD
iso2[13] += NC         # OUTC
iso2[14] += NC         # OUTB

# Decoupling for ISO7741 #2 (secondary side)
c_iso2_sec = C_0805(value="100nF")
c_iso2_sec[1] += vdd_sec
c_iso2_sec[2] += gnd_sec

# Decoupling for ISO7741 #2 (primary side)
c_iso2_pri = C_0805(value="100nF")
c_iso2_pri[1] += vdd
c_iso2_pri[2] += gnd

# ============================================================
# SN65HVD230 CAN transceiver (secondary/isolated side)
# ============================================================
can1 = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can1[1] += txd_sec     # D   (TXD in from isolator)
can1[2] += gnd_sec     # GND
can1[3] += vdd_sec     # VCC (3.3V isolated)
can1[4] += rxd_sec     # R   (RXD out to isolator)
can1[5] += NC          # VREF (unused)
can1[6] += canl        # CANL
can1[7] += canh        # CANH
can1[8] += gnd_sec     # RS -> GND = high-speed mode

# Decoupling for SN65HVD230
c_can = C_0805(value="100nF")
c_can[1] += vdd_sec
c_can[2] += gnd_sec

ERC()
