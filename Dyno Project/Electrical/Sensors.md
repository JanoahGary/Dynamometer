[[Electrical]]


1. Load Cell [S TYPE High Precision Load Cell Scale Sensor Weighting Sensor With Cable Oil Proof Anti for Mixing Station (50kg)]https://www.amazon.com/Portable-High-Precision-Pressure-Tension-Weighing/dp/B0785MXVYK/ref=sr_1_11?crid=3IUYFL25NAZ0H&dib=eyJ2IjoiMSJ9.jOjYAyu5HBL0k37ILPkayxYU7FLBDi3F0lnurLDWO8LqC_t42WAmf6-VmNxyCnquacetS7ulJG0OsmL1c5gZ3hfWvOPPwKNZzWHR9FJUXLE0h_90xzmiPXFXcNXfah_-H6K7lTBslnK9nbH2rr8Y3ctyCV58fxXa9BivFIRlSNkQ0coxhCAs8clHLAgADNbRlQBgqGSTKw6eK3s1T0cFxitOfSCXd_y_iibmMUvi33aQp2FKvwx9zJaFwuoEeKdATU-a-WLTQDYDon5flFnQJVeSWLiWLVXx_Voa5krxJlI._V38kMUTQt8-pnyEdTQLVqs2UuIR8d7wwRPECtoA4XQ&dib_tag=se&keywords=s+type+load+cell+50kg&qid=1797380799&s=industrial&sprefix=%2Cindustrial%2C235&sr=1-11#averageCustomerReviewsAnchor
 1.1 Analog to Digital as well acting as the amp is the [Hk711] *uses its own Arduino library called HK711  because  the amp  has its own clock  and non standard com protocol that's 24 bit*

2. Hall-Effect sensor [US1881]
    








TIP for noise:

*use a **pi (π) filter** ==when you need strong noise or ripple filtering—especially in RF circuits, impedance matching, or low-current DC power supplies—where a simple single capacitor isn't enough==.*

![[Pasted image 20261215115721.png]]![[Pasted image 20261215115753.png]]Some of the few noticeable difference between the bypass capacitor and decoupling capacitors are , the bypass capacitor is designed to **shunt the noise signals** where as the decoupling capacitors are designed to **smoothen the signal** by stabilizing the distorted signal. For shunting the signal we can just use a single electrolytic capacitor but for soothing the signal we will need two different types of capacitor.

*Some stuff regarding open collecter adn totem wiring HINT: open collector always needs a pull up resistor*
![[Pasted image 20261215144640.png]]

![[Pasted image 20261215144804.png]]