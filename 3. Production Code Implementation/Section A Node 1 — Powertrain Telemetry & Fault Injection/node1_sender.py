import can
import time
import random

# Initialize bus connection via virtual network layer
bus = can.interface.Bus(interface='udp_multicast', channel='225.0.0.250')

print("==========================================================")
print("Node 1: EV Powertrain Simulator Active [Fault Engine Ready]")
print("==========================================================")

state_toggle = True

try:
    while True:
        if state_toggle:
            # Simulate normal operating conditions
            voltage = random.randint(350, 400) 
            motor_temp = random.randint(30, 80) 
            print(f"Transmission: [NORMAL] -> Voltage: {voltage}V, Temp: {motor_temp}°C")
        else:
            # Force a critical battery sag and thermal runway scenario
            voltage = random.randint(280, 310)   
            motor_temp = random.randint(110, 130) 
            print(f"Transmission: [⚠️ FAULT INJECTED] -> Voltage: {voltage}V, Temp: {motor_temp}°C")

        # Byte Serialization (Bitwise Operations for Automotive Packing)
        # Pack 16-bit voltage into Byte 0 and Byte 1 (Big-Endian)
        # Pack 8-bit temperature into Byte 2
        data_payload = [
            (voltage >> 8) & 0xFF, 
            voltage & 0xFF, 
            motor_temp, 
            0x00, 0x00, 0x00, 0x00, 0x00  # Data padding for standard 8-byte frame
        ]

        # Construct standard CAN message with Arbitration ID 0x0A1
        msg = can.Message(arbitration_id=0x0A1, data=data_payload, is_extended_id=False)
        bus.send(msg)
        
        # Alternate states every 2 seconds to showcase edge responsiveness
        state_toggle = not state_toggle
        time.sleep(2) 
        
except KeyboardInterrupt:
    print("\nSimulation terminated by user.")