from skidl import *

# ============ INPUT / OUTPUT NODES ============
cell0   = Net("CELL0")
cell1   = Net("CELL1")
cell2   = Net("CELL2")
cell3   = Net("CELL3")
cell4   = Net("CELL4")
cell5   = Net("CELL5")
pack_p  = Net("PACK+")
pack_n  = Net("PACK-")
can_txd = Net("CAN_TXD")
can_rxd = Net("CAN_RXD")

canh    = Net("CANH")
canl    = Net("CANL")
chg     = Net("CHG")
dsg     = Net("DSG")

# ============ INTERNAL NODES ============
vdd33   = Net("VDD33")
gnd     = Net("GND")

# ============ BQ76920 AFE (5S monitor) ============
bq = Part("test", "BQ76920", footprint="test:BQ76920")
bq[1]  += dsg                 # DSG driver output
bq[2]  += chg                 # CHG driver output
bq[3]  += pack_n              # VSS (chip ground)
bq[4]  += Net("SDA")          # I2C data (to host MCU)
bq[5]  += Net("SCL")          # I2C clock (to host MCU)
bq[6]  += NC                  # TS1 thermistor (unused)
bq[7]  += Net("CAP1")         # internal cap node (unused)
bq[8]  += Net("SRP")          # current-sense +
bq[9]  += Net("SRN")          # current-sense -
bq[10] += pack_p              # BAT (top of stack)
bq[11] += NC                  # NC
bq[12] += cell5               # VC5
bq[13] += cell4               # VC4
bq[14] += cell3               # VC3
bq[15] += cell2               # VC2
bq[16] += cell1               # VC1
bq[17] += cell0               # VC0
bq[18] += vdd33               # REGOUT (3.3V LDO output)
bq[19] += pack_p              # REGSRC (LDO input from pack)
bq[20] += NC                  # ALERT (unused)

# ============ BQ76200 high-side FET driver ============
bq76 = Part("test", "BQ76200", footprint="test:BQ76200")
bq76[1]  += Net("VDDCP")      # charge-pump output (decoupled below)
bq76[2]  += pack_p            # BAT (top of stack)
bq76[3]  += NC                # NC
bq76[4]  += bq[2]             # CHG_EN driven by AFE CHG
bq76[5]  += vdd33             # CP_EN tied high (enable charge pump)
bq76[6]  += bq[1]             # DSG_EN driven by AFE DSG
bq76[7]  += vdd33             # PMON_EN tied high (pack monitor on)
bq76[8]  += pack_n            # VSS
bq76[9]  += Net("PCHG_EN")    # precharge enable (external control)
bq76[10] += Net("PACKDIV")    # pack voltage divider output
bq76[11] += pack_p            # PACK analog input
bq76[12] += dsg               # DSG gate drive -> DSG output
bq76[13] += NC                # NC
bq76[14] += Net("PCHG")       # precharge gate drive
bq76[15] += NC                # NC
bq76[16] += chg               # CHG gate drive -> CHG output

# ============ Ground reference ============
gnd += pack_n                 # system ground = pack negative

# ============ Decoupling capacitors ============
c_bq   = Part("test", "C", value="100nF", footprint="test:C_0805")
c_bq[1]   += vdd33
c_bq[2]   += gnd

c_bq76 = Part("test", "C", value="100nF", footprint="test:C_0805")
c_bq76[1] += Net("VDDCP")
c_bq76[2] += gnd

# ============ SN65HVD230 CAN transceiver ============
can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can[1] += can_txd             # D  = CAN TXD from controller
can[2] += gnd                 # GND
can[3] += vdd33               # VCC = 3.3V
can[4] += can_rxd             # R  = CAN RXD to controller
can[5] += Net("VREF")         # VCC/2 reference output
can[6] += canl                # CANL bus low
can[7] += canh                # CANH bus high
can[8] += gnd                 # RS tied low => high-speed mode

c_can  = Part("test", "C", value="100nF", footprint="test:C_0805")
c_can[1] += vdd33
c_can[2] += gnd

c_vref = Part("test", "C", value="10uF", footprint="test:C_0805")
c_vref[1] += Net("VREF")
c_vref[2] += gnd

ERC()
