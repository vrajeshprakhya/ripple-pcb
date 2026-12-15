from skidl import *

# ============================================================
# Nets
# ============================================================
vin = Net("VIN")          # 3.3V input
gnd = Net("GND")          # Primary ground
txd = Net("TXD")          # CAN TX from host
rxd = Net("RXD")          # CAN RX to host
canh = Net("CANH")        # CAN bus high
canl = Net("CANL")        # CAN bus low

# Isolated (secondary) domain nets
vdd_iso = Net("VDD_ISO")  # Isolated 3.3V from NXE1S0303MC
gnd_iso = Net("GND_ISO")  # Isolated ground (NOT tied to primary GND)

# Internal signal across the isolation barrier
txd_iso = Net("TXD_ISO")  # TXD after signal isolation
rxd_iso = Net("RXD_ISO")  # RXD before signal isolation

# ============================================================
# Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# Isolated DC-DC (NXE1S0303MC): 3.3V -> 3.3V isolated
# ============================================================
dc1 = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
dc1[1] += gnd        # -VIN
dc1[3] += vin        # +VIN
dc1[7] += gnd_iso    # -VOUT
dc1[8] += vdd_iso    # +VOUT
dc1[14] += NC        # NC pin (exists)

# ============================================================
# Digital isolator #1 (TX direction: primary -> secondary)
# ============================================================
u1 = Part("test", "ISO7741", footprint="test:ISO7741")
u1[1] += vin         # Vcc1
u1[2] += txd         # INA -> TXD from host
u1[3] += NC
u1[4] += NC
u1[5] += NC
u1[6] += NC
u1[7] += NC
u1[8] += gnd         # GND1 (primary)
u1[9] += gnd_iso     # GND2 (secondary)
u1[10] += NC
u1[11] += NC
u1[12] += NC
u1[13] += NC
u1[14] += NC
u1[15] += txd_iso    # OUTA -> isolated TXD
u1[16] += vdd_iso    # Vcc2

# ============================================================
# Digital isolator #2 (RX direction: secondary -> primary)
# ============================================================
u2 = Part("test", "ISO7741", footprint="test:ISO7741")
u2[1] += vin         # Vcc1
u2[2] += rxd_iso     # INA -> isolated RXD
u2[3] += NC
u2[4] += NC
u2[5] += NC
u2[6] += NC
u2[7] += NC
u2[8] += gnd         # GND1 (primary)
u2[9] += gnd_iso     # GND2 (secondary)
u2[10] += NC
u2[11] += NC
u2[12] += NC
u2[13] += NC
u2[14] += NC
u2[15] += rxd        # OUTA -> isolated RXD to host
u2[16] += vdd_iso    # Vcc2

# ============================================================
# CAN transceiver (SN65HVD230) on isolated side
# ============================================================
can1 = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can1[1] += txd_iso   # D (TXD in)
can1[2] += gnd_iso   # GND
can1[3] += vdd_iso   # VCC
can1[4] += rxd_iso   # R (RXD out)
can1[5] += NC        # VREF (unused)
can1[6] += canl      # CANL
can1[7] += canh      # CANH
can1[8] += gnd_iso   # RS -> GND = high-speed mode

# ============================================================
# Decoupling capacitors (100nF on every IC supply pair)
# ============================================================
c_dc_pri = C_0805(value="100nF")
c_dc_pri[1] += vin
c_dc_pri[2] += gnd

c_dc_sec = C_0805(value="100nF")
c_dc_sec[1] += vdd_iso
c_dc_sec[2] += gnd_iso

c_u1_pri = C_0805(value="100nF")
c_u1_pri[1] += vin
c_u1_pri[2] += gnd

c_u1_sec = C_0805(value="100nF")
c_u1_sec[1] += vdd_iso
c_u1_sec[2] += gnd_iso

c_u2_pri = C_0805(value="100nF")
c_u2_pri[1] += vin
c_u2_pri[2] += gnd

c_u2_sec = C_0805(value="100nF")
c_u2_sec[1] += vdd_iso
c_u2_sec[2] += gnd_iso

c_can = C_0805(value="100nF")
c_can[1] += vdd_iso
c_can[2] += gnd_iso

# Bulk decoupling on isolated rail
c_bulk_iso = C_0805(value="10uF")
c_bulk_iso[1] += vdd_iso
c_bulk_iso[2] += gnd_iso

ERC()
