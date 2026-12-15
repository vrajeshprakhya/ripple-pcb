from skidl import *

# ---------------- Nets ----------------
vdd     = Net("VDD")        # Primary 3.3V logic supply
gnd     = Net("GND")        # Primary logic ground
txd     = Net("TXD")        # Input: CAN TX from controller
rxd     = Net("RXD")        # Output: CAN RX to controller
canh    = Net("CANH")       # Output: CAN high bus line
canl    = Net("CANL")       # Output: CAN low bus line
vdd_iso = Net("VDD_ISO")    # Isolated 3.3V (secondary)
gnd_iso = Net("GND_ISO")    # Isolated ground (secondary)
iso_tx  = Net("ISO_TX")     # Internal: isolated TXD to transceiver D
iso_rx  = Net("ISO_RX")     # Internal: isolated RXD from transceiver R

# ---------------- Templates ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------- Isolated DC-DC: NXE1S0303MC ----------------
# Pins: 1:-VIN, 3:+VIN, 7:-VOUT, 8:+VOUT, 14:NC
dc = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
dc[3] += vdd        # +VIN  -> primary 3.3V
dc[1] += gnd        # -VIN  -> primary GND
dc[8] += vdd_iso    # +VOUT -> isolated 3.3V
dc[7] += gnd_iso    # -VOUT -> isolated GND
dc[14] += NC        # No connect

# Decoupling for DC-DC (primary side)
c_dc_pri = C_0805(value="100nF")
c_dc_pri[1] += vdd
c_dc_pri[2] += gnd

# Decoupling for DC-DC (secondary side)
c_dc_sec = C_0805(value="100nF")
c_dc_sec[1] += vdd_iso
c_dc_sec[2] += gnd_iso

# ---------------- Digital Isolator: ISO7741 ----------------
# Pins: 1:Vcc1, 2:INA, 3:INB, 4:INC, 5:IND, 6:INE, 7:INF,
#       8:GND1, 9:GND2, 10:OUTF, 11:OUTE, 12:OUTD, 13:OUTC,
#       14:OUTB, 15:OUTA, 16:Vcc2
iso = Part("test", "ISO7741", footprint="test:ISO7741")
iso[1]  += vdd        # Vcc1  -> primary 3.3V
iso[8]  += gnd        # GND1  -> primary GND
iso[16] += vdd_iso    # Vcc2  -> isolated 3.3V
iso[9]  += gnd_iso    # GND2  -> isolated GND

# Channel A: primary TXD -> isolated side -> transceiver TX input
iso[2]  += tx_d       # INA <- TXD (primary input)
iso[15] += iso_tx     # OUTA -> transceiver D pin

# Channel B: transceiver RX output -> isolated side -> primary RXD output
iso[3]  += iso_rx     # INB <- transceiver R pin
iso[14] += rxd        # OUTB -> RXD (primary output)

# Unused channels -> NC
iso[4]  += NC         # INC
iso[5]  += NC         # IND
iso[6]  += NC         # INE
iso[7]  += NC         # INF
iso[10] += NC         # OUTF
iso[11] += NC         # OUTE
iso[12] += NC         # OUTD
iso[13] += NC         # OUTC

# Decoupling for ISO7741 (primary side)
c_iso_pri = C_0805(value="100nF")
c_iso_pri[1] += vdd
c_iso_pri[2] += gnd

# Decoupling for ISO7741 (secondary side)
c_iso_sec = C_0805(value="100nF")
c_iso_sec[1] += vdd_iso
c_iso_sec[2] += gnd_iso

# ---------------- CAN Transceiver: SN65HVD230 ----------------
# Pins: 1:D(TX in), 2:GND, 3:VCC, 4:R(RX out), 5:VREF,
#       6:CANL, 7:CANH, 8:RS
can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can[1] += iso_tx      # D   <- isolated TXD
can[2] += gnd_iso     # GND -> isolated GND
can[3] += vdd_iso     # VCC -> isolated 3.3V
can[4] += iso_rx      # R   -> isolated RXD
can[5] += NC          # VREF (unused)
can[6] += canl        # CANL bus output
can[7] += canh        # CANH bus output
can[8] += gnd_iso     # RS -> GND = high-speed mode

# Decoupling for SN65HVD230
c_can = C_0805(value="100nF")
c_can[1] += vdd_iso
c_can[2] += gnd_iso

ERC()
