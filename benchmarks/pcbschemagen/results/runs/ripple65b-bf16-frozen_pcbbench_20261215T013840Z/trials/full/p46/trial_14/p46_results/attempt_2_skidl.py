from skidl import *

# ---------------- Nets ----------------
vdd     = Net("VDD")        # Primary 3.3V
gnd     = Net("GND")        # Primary ground
txd     = Net("TXD")        # Input  - CAN TX from host
rxd     = Net("RXD")        # Output - CAN RX to host
canh    = Net("CANH")       # CAN high bus line
canl    = Net("CANL")       # CAN low bus line
vdd_sec = Net("VDD_SEC")    # Isolated 3.3V
gnd_sec = Net("GND_SEC")    # Isolated ground

# ---------------- Templates ----------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# ---------------- Isolated DC-DC (NXE1S0303MC) ----------------
u_pwr = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
u_pwr[1]  += gnd        # -VIN
u_pwr[3]  += vdd        # +VIN (3.3V)
u_pwr[7]  += gnd_sec    # -VOUT
u_pwr[8]  += vdd_sec    # +VOUT (isolated 3.3V)
u_pwr[14] += NC         # NC

# Decoupling for DC-DC primary side
c_pwr_pri = C_0805(value="100nF")
c_pwr_pri[1] += vdd
c_pwr_pri[2] += gnd

# Decoupling for DC-DC secondary side
c_pwr_sec = C_0805(value="100nF")
c_pwr_sec[1] += vdd_sec
c_pwr_sec[2] += gnd_sec

# ---------------- ISO7741 #1 : TXD isolation (primary -> secondary) ----------------
u_iso_tx = Part("test", "ISO7741", footprint="test:ISO7741")
u_iso_tx[1]  += vdd        # Vcc1
u_iso_tx[2]  += tx_d       # INA  <- TXD
u_iso_tx[8]  += gnd        # GND1
u_iso_tx[9]  += gnd_sec    # GND2
u_iso_tx[15] += u_can_d    # OUTA -> to CAN transceiver D (connected below)
u_iso_tx[16] += vdd_sec    # Vcc2
for p in [3, 4, 5, 6, 7, 10, 11, 12, 13, 14]:
    u_iso_tx[p] += NC

# ---------------- ISO7741 #2 : RXD isolation (secondary -> primary, swapped) ----------------
u_iso_rx = Part("test", "ISO7741", footprint="test:ISO7741")
u_iso_rx[1]  += vdd_sec    # Vcc1 (secondary side)
u_iso_rx[2]  += u_can_r    # INA  <- from CAN transceiver R
u_iso_rx[8]  += gnd_sec    # GND1
u_iso_rx[9]  += gnd        # GND2
u_iso_rx[15] += rxd        # OUTA -> RXD output
u_iso_rx[16] += vdd        # Vcc2
for p in [3, 4, 5, 6, 7, 10, 11, 12, 13, 14]:
    u_iso_rx[p] += NC

# ---------------- CAN transceiver (SN65HVD230) ----------------
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[1] += u_iso_tx[15]   # D   <- isolated TXD
u_can[2] += gnd_sec        # GND
u_can[3] += vdd_sec        # VCC
u_can[4] += u_iso_rx[2]    # R   -> isolated RXD
u_can[5] += NC             # VREF
u_can[6] += canl           # CANL
u_can[7] += canh           # CANH
u_can[8] += gnd_sec        # RS -> GND (high-speed mode)

# ---------------- Decoupling for isolators & transceiver ----------------
c_iso_tx_pri = C_0805(value="100nF")
c_iso_tx_pri[1] += vdd
c_iso_tx_pri[2] += gnd

c_iso_tx_sec = C_0805(value="100nF")
c_iso_tx_sec[1] += vdd_sec
c_iso_tx_sec[2] += gnd_sec

c_iso_rx_pri = C_0805(value="100nF")
c_iso_rx_pri[1] += vdd
c_iso_rx_pri[2] += gnd

c_iso_rx_sec = C_0805(value="100nF")
c_iso_rx_sec[1] += vdd_sec
c_iso_rx_sec[2] += gnd_sec

c_can = C_0805(value="100nF")
c_can[1] += vdd_sec
c_can[2] += gnd_sec

# ---------------- CAN bus termination ----------------
r_term = R_0805(value="120")
r_term[1] += canh
r_term[2] += canl

ERC()
