from skidl import *

# ---------------------------------------------------------------------------
# Nets
# ---------------------------------------------------------------------------
vdd        = Net("VDD")        # 3.3V primary supply
gnd        = Net("GND")        # primary ground
txd        = Net("TXD")        # host TX input
rxd        = Net("RXD")        # host RX output
canh       = Net("CANH")       # CAN high output
canl       = Net("CANL")       # CAN low output

# Isolated (secondary) domain
vdd_iso    = Net("VDD_ISO")    # isolated 3.3V
gnd_iso    = Net("GND_ISO")    # isolated ground

# On-isolator signal nets
iso_tx     = Net("ISO_TX")     # isolated TXD (u1 OUTA -> SN65HVD230 D)
iso_rx     = Net("ISO_RX")     # isolated RXD (SN65HVD230 R -> u2 INA)

# ---------------------------------------------------------------------------
# Passive templates
# ---------------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------------------------------------------------------------------
# Isolated DC-DC: NXE1S0303MC  (3.3V in -> 3.3V out, 1W)
#   pin 1 = -VIN, pin 3 = +VIN, pin 7 = -VOUT, pin 8 = +VOUT, pin 14 = NC
# ---------------------------------------------------------------------------
dcdc = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
dcdc[1]  += gnd          # primary -VIN
dcdc[3]  += vdd          # primary +VIN
dcdc[7]  += gnd_iso      # secondary -VOUT
dcdc[8]  += vdd_iso      # secondary +VOUT
dcdc[14] += NC           # NC

# ---------------------------------------------------------------------------
# Digital isolator #1 (TX direction): host TXD -> isolated TX
#   Vcc1=1, INA=2, GND1=8, GND2=9, OUTA=15, Vcc2=16
# ---------------------------------------------------------------------------
u1 = Part("test", "ISO7741", footprint="test:ISO7741")
u1[1]  += vdd            # Vcc1 (primary supply)
u1[2]  += tx            # INA  (primary input)
u1[8]  += gnd            # GND1 (primary ground)
u1[9]  += gnd_iso        # GND2 (secondary ground)
u1[15] += iso_tx         # OUTA (secondary output)
u1[16] += vdd_iso        # Vcc2 (secondary supply)
# unused channels -> NC
u1[3]  += NC
u1[4]  += NC
u1[5]  += NC
u1[6]  += NC
u1[7]  += NC
u1[10] += NC
u1[11] += NC
u1[12] += NC
u1[13] += NC
u1[14] += NC

# ---------------------------------------------------------------------------
# Digital isolator #2 (RX direction): isolated RX -> host RXD
# ---------------------------------------------------------------------------
u2 = Part("test", "ISO7741", footprint="test:ISO7741")
u2[1]  += vdd_iso        # Vcc1 (secondary supply)
u2[2]  += iso_rx         # INA  (secondary input)
u2[8]  += gnd_iso        # GND1 (secondary ground)
u2[9]  += gnd            # GND2 (primary ground)
u2[15] += rxd            # OUTA (primary output)
u2[16] += vdd            # Vcc2 (primary supply)
# unused channels -> NC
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

# ---------------------------------------------------------------------------
# CAN transceiver: SN65HVD230  (3.3V, high-speed)
#   D=1, GND=2, VCC=3, R=4, VREF=5, CANL=6, CANH=7, RS=8
# ---------------------------------------------------------------------------
t = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
t[1] += iso_tx           # D   (TXD from isolator)
t[2] += gnd_iso          # GND
t[3] += vdd_iso          # VCC (3.3V isolated)
t[4] += iso_rx           # R   (RXD to isolator)
t[5] += NC               # VREF (unused)
t[6] += canl             # CANL
t[7] += canh             # CANH
t[8] += gnd_iso          # RS -> GND = high-speed mode

# ---------------------------------------------------------------------------
# Decoupling: 100nF on every IC supply/ground pair (both isolation domains)
# ---------------------------------------------------------------------------
# NXE1S0303MC primary side
c_dcdc_pri = C_0805(value="100nF")
c_dcdc_pri[1] += vdd
c_dcdc_pri[2] += gnd

# ISO7741 u1 primary side
c_u1_pri = C_0805(value="100nF")
c_u1_pri[1] += vdd
c_u1_pri[2] += gnd

# ISO7741 u2 primary side
c_u2_pri = C_0805(value="100nF")
c_u2_pri[1] += vdd
c_u2_pri[2] += gnd

# SN65HVD230 (secondary side)
c_trx_sec = C_0805(value="100nF")
c_trx_sec[1] += vdd_iso
c_trx_sec[2] += gnd_iso

# ISO7741 u1 secondary side
c_u1_sec = C_0805(value="100nF")
c_u1_sec[1] += vdd_iso
c_u1_sec[2] += gnd_iso

# ISO7741 u2 secondary side
c_u2_sec = C_0805(value="100nF")
c_u2_sec[1] += vdd_iso
c_u2_sec[2] += gnd_iso

# Bulk capacitor on isolated rail
c_bulk = C_0805(value="10uF")
c_bulk[1] += vdd_iso
c_bulk[2] += gnd_iso

ERC()
