from skidl import *

# Nets
vin = Net("VIN")
vout = Net("VOUT")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
sw = Net("SW")

gnd_pri = Net("GND_PRI")
gnd_sec = Net("GND_SEC")

vcc_pri = Net("VCC_PRI")
vdd_sec = Net("VDD_SEC")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# Power Supply for Driver
iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_pwr[1] += vin       # +VIN
iso_pwr[2] += gnd_pri   # -VIN
iso_pwr[7] += vdd_sec   # +VOUT
iso_pwr[6] += gnd_sec   # 0V
iso_pwr[5] += gnd_sec   # -VOUT (connected to GND_SEC for this config)

# Gate Driver
u1 = Part("test", "UCC21710", footprint="test:UCC21710")
u1[15] += vcc_pri       # VCC
u1[9] += gnd_pri        # GND
u1[3] += gnd_pri        # COM
u1[5] += vdd_sec        # VDD
u1[8] += gnd_sec        # VEE
u1[10] += pwm_h         # IN+
u1[11] += pwm_l         # IN-
u1[14] += vcc_pri       # RST/EN (Active High)

# Decoupling
c_vcc = C_0805(value="100nF")
c_vcc[1] += vcc_pri
c_vcc[2] += gnd_pri

c_vdd = C_0805(value="100nF")
c_vdd[1] += vdd_sec
c_vdd[2] += gnd_sec

# MOSFETs
qh = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
ql = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

qh[2] += vin            # Drain
qh[3] += sw             # Source

ql[2] += sw             # Drain
ql[3] += gnd_sec        # Source

# Gate Drive Circuits (Separate Turn-on/off)
def add_gate_drive(driver_pin, mosfet_gate):
    # Turn-on path
    r_on = R_0805(value="10")
    d_on = D_SOD123()
    # Turn-off path
    r_off = R_0805(value="4.7")
    d_off = D_SOD123()
    
    # Driver to Resistors
    driver_pin += r_on[1]
    driver_pin += r_off[1]
    
    # Resistors to Gate
    r_on[2] += mosfet_gate
    r_off[2] += mosfet_gate
    
    # Anti-parallel diodes for speed control
    # d_on allows fast turn-off via r_off, d_off allows fast turn-on via r_on
    d_on[1] += driver_pin
    d_on[2] += mosfet_gate
    
    d_off[1] += mosfet_gate
    d_off[2] += driver_pin

add_gate_drive(u1[4], qh[1]) # OUTH to QH Gate
add_gate_drive(u1[6], ql[1]) # OUTL to QL Gate

# Buck Output Filter
l1 = Part("test", "Inductor_power", footprint="test:Inductor_power")
l1[1,2,3,4,5,6] += sw
l1[7,8,9,10,11,12] += vout

c_out = C_film(value="1uF")
c_out[1] += vout
c_out[2] += gnd_sec

# Input Filter
c_in = C_film(value="1uF")
c_in[1] += vin
c_in[2] += gnd_pri

# Unused pins
u1[1] += NC # AIN
u1[2] += NC # OC
u1[7] += NC # CLMPI
u1[12] += NC # RDY
u1[13] += NC # FLT
u1[16] += NC # APWM

# Primary supply (Assuming VIN provides VCC_PRI via a regulator not shown, 
# or connected for the sake of connectivity in this schematic)
r_vcc = R_0805(value="1k")
vin += r_vcc[1]
r_vcc[2] += vcc_pri

ERC()
