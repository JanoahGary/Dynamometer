# Rules And Design Goals For Dynomometer Firmware
*A comprehensive outline of all factors needed to be accounted for in the design of the dynomometer firmware.*
[[Dyno Overview]]
## Goals For Firmware
- **Count Pulses To Calculate RPM**
- **Read Torque Values From Load Cell**
- **Calculate Horsepower Using Both RPM and Torque**

## Relevant Formulas 
*Formulas That Use Measured Values To Display A Graph With Each Calculated Value Plotted Against Time*
- **Horsepower**:  *(RPM * Torque) / 5252*
- **RPM**:  *Total Revolutions / Time*
- **Torque**:  *(R * F)sin($\theta$)

## Sensors Used
*Sensors Needed To Collect Measurements To Be Used In Calculations*
- **Load Cell:** Measures Torque
- *Videos For Load Cell:* https://www.youtube.com/watch?v=kRDQ4oYWUjM
- **Temperature Sensor:** Measures Temperature (Ensures Safe Operating Conditions)
- *Videos For Temperature Sensor:*
- **Optical Rotary Encoder:** Measures Revolutions
- *Videos For Optical Rotary Encoder:*

## Microcontroller
*Microcontroller Used To Receive Data From Sensors, Run Calculations, And Send Data*
- **Arduino Uno Q:** *Main Microcontroller To Be Used For Finished Dynomometer*
- **Arduino Nano:** *Prototype/Experimental Microcontroller*


## Relevant Coding Libraries
- **Matplotlib:** *Used For Creating Graphs*
- **Pyserial:** *Used For Receiving Data Over Serial Buses*
- **NumPy:** *Used For Creating Arrays Needed For Graphs*
## !! Must Be Addressed
- **How Will Time Be Tracked** <- *Use A Sleep Function To Calculate RPM Over Fixed Intervals*

## Architecture Overview
- **Microcontroller Counts Pulses From Sensor And Calculates RPM**
- **Microcontroller Receives Torque Value From Load Cell**
- **Microcontroller Firmware Calculates Horsepower**
- **Microcontroller Sends These Values Over USB Serial To A Connected Laptop**
- **Python Program Constructs A Live Graph Using Matplotlib That Plots Torque and Horsepower against RPM**
