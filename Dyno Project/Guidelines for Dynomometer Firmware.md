# Rules And Design Goals For Dynomometer Firmware
*A comprehensive outline of all factors needed to be accounted for in the design of the dynomometer firmware.*

## Goals For Firmware
- **Display Graph** 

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
- **Arduino Uno Q:** 
- **Arduino Nano:** 


## Relevant Coding Libraries

## !! Must Be Addressed
- **How Will Time Be Tracked**


