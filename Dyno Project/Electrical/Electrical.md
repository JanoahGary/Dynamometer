[[Dyno Overview]]

Electrical wiring connects to sensors, magnets and power supplies and micro controllerless.

*Goals*
1. Magnet configuration 
		-3 parallel branches
		-12 coils with each receiving  4 receiving 7.5v  due to 30v/4 coils and 20A/3 branches 6.6A per breach
		-pi/6 radians apart 
		-have a schotty diode in for fylback protection for each branch
		-![[Pasted image 20261219105726.png]]

		-have a mosfet(this is very complicated ngl I need help Im sorry its just this shit is genuily evil) (I beleive we need to build the first coil and determine inductance and resistance first) that is linked to the arduino for PWM so we can control its strength 
		![[Pasted image 20261219110023.png]]!