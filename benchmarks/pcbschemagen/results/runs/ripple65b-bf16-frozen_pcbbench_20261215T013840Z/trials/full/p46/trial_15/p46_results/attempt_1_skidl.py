from skidl import *

# ---------------- Nets ----------------
vdd      = Net("VDD")        # Primary 3.3V input
gnd      = Net("GND")        # Primary ground
txd      = Net("TXD")        # Primary TXD input
rxd      = Net("RXD")        # Primary RXD output
canh     = Net("CANH")       # CAN high output
canl     = Net("CANL")       # CAN low output

# Isolated (secondary) domain nets
vdd_iso  = Net("VDD_ISO")    # Isolated 3.3V from DC-DC
gnd_iso  = Net("GND_ISO")    # Isolated ground
txd_iso  = Net("TXD_ISO")    # Isolated TXD to transceiver
rxd_iso  = Net("RXD_ISO")    # Isolated RXD from transceiver

# ---------------- Templates ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------- Isolated DC-DC (NXE1S0303MC) ----------------
# Pin map: 1=-VIN, 3=+VIN, 7=-VOUT, 8=+VOUT, 14=NC
dcdc = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
dcdc[3]  += vdd        # +VIN (primary)
dcdc[1]  += gnd        # -VIN (primary)
dcdc[8]  += vdd_iso    # +VOUT (secondary)
dcdc[7]  += gnd_iso    # -VOUT (secondary)
dcdc[14] += NC         # NC

# ---------------- Digital Isolator (ISO7741) ----------------
# Side 1 (primary): Vcc1=1, INA=2, INB=3, GND1=8
# Side 2 (secondary): GND2=9, OUTA=15, OUTB=14, Vcc2=16
iso = Part("test", "ISO7741", footprint="test:ISO7741")
iso[1]  += vdd         # Vcc1
iso[8]  += gnd         # GND1
iso[2]  += txd         # INA  <- primary TXD
iso[3]  += rxd_iso     # INB  <- isolated RXD from transceiver
iso[15] += txd_iso     # OUTA -> isolated TXD to transceiver
iso[14] += rxd         # OUTB -> primary RXD output
iso[9]  += gnd_iso     # GND2
iso[16] += vdd_iso     # Vcc2
# Unused channels
iso[4]  += NC          # INC
iso[5]  += NC          # IND
iso[6]  += NC          # INE
iso[7]  += NC          # INF
iso[10] += NC          # OUTF
iso[11] += NC          # OUTE
iso[12] += NC          # OUTD
iso[13] += NC          # OUTC

# ---------------- CAN Transceiver (SN65HVD230) ----------------
# Pins: 1=D(TXD in), 2=GND, 3=VCC, 4=R(RXD out),
#       5=VREF, 6=CANL, 7=CANH, 8=RS
can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can[1]  += txd_iso     # D  <- isolated TXD
can[2]  += gnd_iso     # GND
can[3]  += vdd_iso     # VCC
can[4]  += rxd_iso     # R  -> isolated RXD
can[5]  += NC          # VREF (unused)
can[6]  += canl        # CANL output
can[7]  += canh        # CANH output
can[8]  += gnd_iso     # RS -> GND = high-speed mode

# ---------------- Decoupling Capacitors (100nF) ----------------
# Primary side: ISO7741 side 1 and DC-DC primary
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

# Secondary side: ISO7741 side 2
c2 = C_0805(value="100nF")
c2[1] += vdd_iso
c2[2] += gnd_iso

# Secondary side: SN65HVD230
c3 = C_0805(value="100nF")
c3[1] += vdd_iso
c3[2] += gnd_iso

# DC-DC primary input decoupling
c4 = C_0805(value="100nF")
c4[1] += vdd
c4[2] += gnd

ERC()
