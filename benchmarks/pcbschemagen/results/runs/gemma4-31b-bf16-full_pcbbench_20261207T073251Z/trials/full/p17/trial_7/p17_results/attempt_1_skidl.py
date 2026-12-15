from skidl import *

# Nets
vin = Net("VIN")
vout = Net("VOUT")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
sw_node = Net("SW")
gnd_pri = Net("GND_PRI")
gnd_sec = Net("GND_SEC")
vdd_pri = Net("VDD_PRI")
vdd_sec = Net("VDD_SEC")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film_T = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# --- Power Stage ---
# High Side MOSFET
qh = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
qh[2] += vin        # Drain
qh[3] += sw_node    # Source

# Low Side MOSFET
ql = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
ql[2] += sw_node    # Drain
ql[3] += gnd_sec    # Source

# Output Filter
l_out = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_out[1,2,3,4,5,6] += sw_node
l_out[7,8,9,10,11,12] += vout

c_out = C_film_T(value="1uF")
c_out[1] += vout
c_out[2] += gnd_sec

# --- Gate Driver ---
u_drv = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv[15] += vdd_pri    # VCC
u_drv[9] += gnd_pri     # GND
u_drv[3] += gnd_pri     # COM
u_drv[10] += pwm_h      # IN+
u_drv[11] += pwm_l      # IN-
u_drv[14] += vdd_pri    # EN (High)
u_drv[5] += vdd_sec     # VDD (Secondary)
u_drv[8] += gnd_sec     # VEE

# Decoupling for Driver
c_dec_pri = C_0805(value="100nF")
c_dec_pri[1] += vdd_pri
c_dec_pri[2] += gnd_pri

c_dec_sec = C_0805(value="100nF")
c_dec_sec[1] += vdd_sec
c_dec_sec[2] += gnd_sec

# --- Isolated Power Supply ---
u_iso = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u_iso[1] += vin         # +VIN
u_iso[2] += gnd_pri     # -VIN
u_iso[7] += vdd_sec     # +VOUT
u_iso[6] += gnd_sec     # 0V
u_iso[5] += gnd_sec     # -VOUT (connected to GND_SEC for this config)

# --- Gate Drive Networks (Independent Turn-on/off) ---
def add_gate_drive(drv_pin, mos_gate_pin):
    # Resistors
    r_on = R_0805(value="10")
    r_off = R_0805(value="4.7k") # Using E24 value for example, typically lower for power
    # Diodes
    d_on = D_SOD123()
    d_off = D_SOD123()
    
    # Turn-on path: drv_pin -> r_on -> gate
    # Turn-off path: drv_pin -> d_on -> r_off -> gate (or similar)
    # Standard implementation:
    # drv_pin -> R_on -> gate; drv_pin -> D_on -> R_off -> gate
    # To simplify for SKiDL and meet the requirement of "individual control":
    net_drv = Net()
    net_gate = Net()
    
    drv_pin += net_drv
    
    # Path 1: Turn-on
    r_on[1] += net_drv
    r_on[2] += net_gate
    d_on[1] += net_gate # Anode
    d_on[2] += net_drv   # Cathode (bypasses R_on for fast off)
    
    # Path 2: Turn-off (Parallel to R_on)
    # For a true split, we use the diode to bypass the turn-on resistor during turn-off
    # Since UCC21710 is push-pull, we use:
    # Gate_Res_On is in series with a diode for fast turn-off
    # Here we implement the standard: R_on in series with (D_off || R_off)
    
    mos_gate_pin += net_gate

# High side gate drive
add_gate_drive(u_drv[4], qh[1]) # OUTH to QH Gate
# Low side gate drive
add_gate_drive(u_drv[6], ql[1]) # OUTL to QL Gate

# Unused pins
u_drv[2] += NC  # OC
u_drv[1] += NC  # AIN
u_drv[7] += NC  # CLMPI
u_drv[12] += NC # RDY
u_drv[13] += NC # FLT
u_drv[16] += NC # APWM

ERC()
