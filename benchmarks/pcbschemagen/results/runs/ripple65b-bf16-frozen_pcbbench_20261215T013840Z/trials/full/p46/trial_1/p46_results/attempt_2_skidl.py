from skidl import *

# ============ Nets ============
vdd     = Net("VDD")          # 3.3V primary supply (input)
gnd     = Net("GND")          # primary/logic ground (input)
tx_d    = Net("TXD")          # input
rx_d    = Net("RXD")          # input
canh    = Net("CANH")         # output
canl    = Net("CANL")         # output

vdd_iso = Net("VDD_ISO")      # isolated 3.3V rail
gnd_iso = Net("GND_ISO")      # isolated ground
txd_iso = Net("TXD_ISO")      # isolated TXD (to transceiver D)
rxd_iso = Net("RXD_ISO")      # isolated RXD (from transceiver R)
vref    = Net("VREF")         # transceiver reference (VCC/2)

# ============ Templates ============
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============ ICs ============
u1 = Part("test", "ISO7741", footprint="test:ISO7741")       # TXD isolation
u2 = Part("test", "ISO7741", footprint="test:ISO7741")       # RXD isolation
u3 = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")  # isolated DC-DC
u4 = Part("test", "SN65HVD230", footprint="test:SN65HVD230")    # CAN transceiver

# ============ ISO7741 #1 : TXD (logic -> isolated) ============
u1[1]  += vdd        # Vcc1
u1[2]  += tx_d       # INA  = TXD from MCU
u1[3,4,5,6,7] += NC  # unused inputs INB..INF
u1[8]  += gnd        # GND1
u1[9]  += gnd_iso    # GND2
u1[10,11,12,13,14] += NC  # unused outputs OUTB..OUTF
u1[15] += txd_iso    # OUTA -> transceiver D
u1[16] += vdd_iso    # Vcc2

# ============ ISO7741 #2 : RXD (isolated -> logic) ============
# Domains swapped so signal flows isolated -> logic
u2[1]  += vdd_iso    # Vcc1 (isolated side)
u2[2]  += NC         # INA unused
u2[3]  += rxd_iso    # INB  = RXD from transceiver
u2[4,5,6,7] += NC    # unused inputs INC..INF
u2[8]  += gnd_iso    # GND1
u2[9]  += gnd        # GND2 (logic side)
u2[10,11,12,13] += NC  # unused outputs OUTA..OUTD
u2[14] += rx_d       # OUTB -> RXD to MCU
u2[15] += NC         # OUTF unused
u2[16] += vdd        # Vcc2 (logic side)

# ============ NXE1S0303MC : isolated 3.3V ============
u3[1]  += gnd        # -VIN
u3[3]  += vdd        # +VIN
u3[7]  += gnd_iso    # -VOUT
u3[8]  += vdd_iso    # +VOUT
u3[14] += NC         # NC

# ============ SN65HVD230 : CAN transceiver ============
u4[1] += txd_iso     # D   (TXD in from isolator)
u4[2] += gnd_iso     # GND
u4[3] += vdd_iso     # VCC
u4[4] += rxd_iso     # R   (RXD out to isolator)
u4[5] += vref        # VREF (VCC/2)
u4[6] += canl        # CANL output
u4[7] += canh        # CANH output
u4[8] += gnd_iso     # RS -> GND = high-speed mode

# ============ VREF bypass (100nF to GND_ISO) ============
c_vref = C_0805(value="100nF")
u4[5] += c_vref[1]
c_vref[2] += gnd_iso

# ============ 100nF decoupling for every IC ============
# u1 : both sides
c1 = C_0805(value="100nF"); c1[1] += vdd;      c1[2] += gnd
c2 = C_0805(value="100nF"); c2[1] += vdd_iso;  c2[2] += gnd_iso

# u2 : both sides
c3 = C_0805(value="100nF"); c3[1] += vdd_iso;  c3[2] += gnd_iso
c4 = C_0805(value="100nF"); c4[1] += vdd;      c4[2] += gnd

# u3 : primary and secondary
c5 = C_0805(value="100nF"); c5[1] += vdd;      c5[2] += gnd
c6 = C_0805(value="100nF"); c6[1] += vdd_iso;  c6[2] += gnd_iso

# u4 : isolated side
c7 = C_0805(value="100nF"); c7[1] += vdd_iso;  c7[2] += gnd_iso

ERC()
