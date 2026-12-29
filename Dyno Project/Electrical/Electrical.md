[[Dyno Overview]]

Electrical wiring connects to sensors, magnets and power supplies and micro controllerless.

*Goals*
1. Magnet configuration 
		-3 parallel branches
		-12 coils with each receiving  4 receiving 7.5v  due to 30v/4 coils and 20A/3 branches 6.6A per breach
		
		-- or maybe all in series so the resistance(adds) of all the coils added is 2.55OHMS (each is .21 estimate) and our voltage given is 30 so the 20 amps we can draw we only pull like 11.6A which is chill but for long periods will be a problem hence PWM is needed
		#motors and magents are both inductors so im looking into that and i think its a very good direction
		
		-pi/6 radians apart 
		-have a schotty diode in for fylback protection for each branch
		-![[Pasted image 20261219105726.png]]

		-have a mosfet(this is very complicated ngl I need help Im sorry its just this shit is genuily evil) (I beleive we need to build the first coil and determine inductance and resistance first) that is linked to the arduino for PWM so we can control its strength 
		![[Pasted image 20261219110023.png]]!
	- Arduino Uno R3
- Power MOSFET
- MOSFET gate driver
- Flyback diode
- Current sensor
- Temperature sensors
- Fuse and independent overcurrent protection

2. Shoes for Magnets![[Pasted image 20261222230427.png]]after coducting research there turns out to be a purpose behind the elavated recangular plains on the show its to allow a
3. ![[Pasted image 20261222231606.png]]![[Pasted image 20261222233334.png]]
4. the ring that holds the shoe is aluminum(non maganetic material) while the actual elavated shoe is steel
5. put a drill hole small that attaches the coil to 
	6. Hot rolled 1010 steel is the choice for the core
	
	
	for the theading take a look at this
	![[Pasted image 20261226182757.png]]![[Pasted image 20261226182844.png]]