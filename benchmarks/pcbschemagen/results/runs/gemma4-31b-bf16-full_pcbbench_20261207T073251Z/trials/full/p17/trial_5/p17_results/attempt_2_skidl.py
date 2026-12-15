from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")

gnd_pri = Net("GND_PRI")
gnd_sec = Net("GND_SEC")

vdd_pri = Net("VDD_PRI") 
vdd_sec = Net("VDD_SEC") 
vee_sec = Net("VEE_SEC") 

sw_node = Net("SW")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# --- Components ---

# Isolated DC/DC for Gate Driver Power
iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_pwr[1] += vin        # +VIN
iso_pwr[2] += gnd_pri    # -VIN
iso_pwr[7] += vdd_sec    # +VOUT
iso_pwr[6] += gnd_sec    # 0V
iso_pwr[5] += vee_sec    # -VOUT

# Isolated Gate Driver
u1 = Part("test", "UCC21710", footprint="test:UCC21710")
u1[15] += vdd_pri        # VCC
u1[9]  += gnd_pri        # GND
u1[3]  += gnd_pri        # COM
u1[5]  += vdd_sec        # VDD
u1[8]  += vee_sec        # VEE
u1[10] += pwm_h          # IN+
u1[11] += pwm_l          # IN-
u1[14] += vdd_pri        # RST/EN

# Fix: Use unique nets for unused pins to avoid role conflicts in ERC
u1[1] += Net("NC_AIN")
u1[2] += Net("NC_OC")
u1[7] += Net("NC_CLMPI")
u1[12] += Net("NC_RDY")
u1[13] += Net("NC_FLT")
u1[16] += Net("NC_APWM")

# Decoupling
c_pri = C_0805(value="100nF")
c_pri[1] += vdd_pri
c_pri[2] += gnd_pri

c_sec = C_0805(value="100nF")
c_sec[1] += vdd_sec
c_sec[2] += gnd_sec

# MOSFETs
qh = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
ql = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

qh[2] += vin             # Drain
qh[3] += sw_node         # Source

ql[2] += sw_node         # Drain
ql[3] += gnd_sec         # Source

# Gate Drive Circuitry - High Side (Turn-on/off control)
r_on_h = R_0805(value="10")
r_off_h = R_0805(value="4.7")
d_off_h = D_SOD123()

u1[4] += r_on_h[1]       # Driver OUTH -> R_on
r_on_h[2] += qh[1]       # R_on -> Gate
qh[1] += d_off_h[1]      # Gate -> D_off (Anode)
d_off_h[2] += r_off_h[1] # D_off (Cathode) -> R_off
r_off_h[2] += u1[4]      # R_off -> Driver OUTH (Pull-down path)

# Gate Drive Circuitry - Low Side (Turn-on/off control)
r_on_l = R_0805(value="10")
r_off_l = R_0805(value="4.7")
d_off_l = D_SOD123()

u1[6] += r_on_l[1]       # Driver OUTL -> R_on
r_on_l[2] += ql[1]       # R_on -> Gate
ql[1] += d_off_l[1]      # Gate -> D_off (Anode)
d_off_l[2] += r_off_l[1] # D_off (Cathode) -> R_off
r_off_l[2] += u1[6]      # R_off -> Driver OUTL

# Output Filter
l1 = Part("test", "Inductor_power", footprint="test:Inductor_power")
l1[1,2,3,4,5,6] += sw_node
l1[7,8,9,10,11,12] += vout

c_out = C_film(value="100uF")
c_out[1] += vout
c_out[2] += gnd_sec

# Input Filter
c_in = C_film(value="10uF")
c_in[1] += vin
c_in[2] += gnd_pri

# Logic Power
vdd_pri += vin 

ERC()
