=== car-wont-start-no-crank | Car won't start: no crank, just a click or nothing | Turn the key and nothing happens, or you only hear a click? Here is how to tell a flat battery from a bad starter, a corroded terminal or a faulty relay. | In the game, Level 1 "Won't start" missions are built around exactly these faults: weak batteries, loose terminals and dead starter relays.
When you turn the key (or press START) and the engine does not turn over at all, the problem is almost always in the **starting circuit**: the battery, the cables, the starter relay or the starter motor itself. The good news is that this circuit is simple, and a few measurements will point to the culprit.

## First, listen carefully

The sound the car makes is your first clue:

| What you hear | Most likely cause |
|---|---|
| Nothing at all, dash lights dim or dead | Flat battery or a loose/corroded battery terminal |
| A single loud click, dash lights stay bright | Starter motor or its solenoid |
| Rapid clicking (tick-tick-tick) | Battery too weak to hold the solenoid in |
| Nothing, but dash lights are bright | Starter relay, ignition switch, neutral/clutch safety switch or a fuse |

## Step 1: Check the battery voltage

Put a multimeter on DC volts across the battery posts with everything switched off.

- **12.6 V or more**: fully charged.
- **12.4 V**: about 75% charged, usually still fine.
- **12.2 V or less**: half charged or worse; it may not have enough power to crank.

Then watch the reading while someone tries to start. A healthy battery stays **above about 9.6–10 V** while cranking. If it collapses far below that, the battery is weak or there is a bad connection.

## Step 2: Look at the connections

A battery can read 12.6 V and still fail to start the car if a terminal is loose or covered in white or green corrosion. The voltage looks fine with no load, but the moment the starter draws hundreds of amps, the dirty connection cannot carry it. Clean and tighten both terminals, and follow the thick negative cable to where it bolts to the engine or body.

## Step 3: Check the starter signal

If the battery is good but nothing happens, check whether the starter is being told to work. With the key in START, the small wire on the starter solenoid should show close to battery voltage. If it does not, the problem is **upstream**: the starter relay, a blown fuse, the ignition switch, or the gear selector/clutch safety switch.

If the signal arrives but the starter does not spin, the starter motor or solenoid is the likely fault.

## Step 4: Use a jump starter as a test

Connecting a jump pack or jumper cables is also a diagnostic step. If the car cranks strongly with the extra power, the battery (or its charging) is the problem. If it still only clicks, look at the starter and its wiring instead.

> Measure before you replace. A new battery will not fix a corroded ground strap, and a new starter will not fix a dead relay.

## Quick checklist

1. Battery voltage at rest (12.4–12.6 V is good).
2. Battery voltage while cranking (should stay above ~10 V).
3. Terminals clean and tight, ground strap intact.
4. Starter signal present in START.
5. Fuses and starter relay checked.
=== cranks-but-wont-start | Engine cranks but won't start | The starter turns the engine normally but it never fires. Learn the three things every engine needs and how to check fuel, spark and sensor signals in a logical order. | Several game missions crank normally but never start, from a dead fuel pump relay to a failed crankshaft sensor.
If the starter spins the engine at a normal speed but it never catches, the starting circuit is doing its job. The problem is that the engine is missing one of the things it needs to run. Every petrol engine needs three things at the right moment: **air, fuel and spark**, plus the control unit's permission to use them.

## Think in three groups

| Missing ingredient | Typical causes |
|---|---|
| Fuel | Fuel pump not running, blown pump fuse, failed pump relay, empty tank, blocked filter |
| Spark | Failed crankshaft position sensor, bad ignition coil power supply, ECU fault |
| Permission | Immobiliser not recognising the key, ECU without power or ground |

## Step 1: Listen for the fuel pump

When you switch the ignition on, most cars run the fuel pump for about two seconds to build pressure. Stand near the rear of the car and listen for a short hum. **No hum** points to the pump, its fuse, its relay or its wiring.

## Step 2: Check fuel pressure

A fuel pressure gauge on the fuel rail gives a clear answer. Port-injection engines usually need roughly **3 to 4 bar** (about 40–60 psi); check the value for your engine. Zero pressure means the pump is not delivering. Low pressure that drops quickly can mean a weak pump, a blocked filter or a leaking regulator.

## Step 3: Check for spark and the crank signal

The engine control unit only fires the coils and injectors when it knows the engine is turning. It learns this from the **crankshaft position sensor**. If that sensor fails, the engine cranks happily but the computer never fires anything. Many scan tools show engine speed (RPM) while cranking: if RPM stays at zero while the engine is clearly turning, suspect the crank sensor or its wiring.

## Step 4: Read the codes

Even when the check-engine light is not on, stored trouble codes can help. Codes such as `P0335` (crankshaft sensor circuit) or `P0230` (fuel pump primary circuit) point you straight at the system to test.

## Step 5: Don't forget power and ground

The engine computer, the coils and the injectors all need good power and a good ground. A blown main fuse or a corroded ground strap can kill several systems at once. Measuring voltage at the component, not just at the battery, finds these faults quickly.

> A good order of work: codes first, then fuel pump sound, then fuel pressure, then spark and RPM signal. Each test removes a whole group of possible causes.

## Summary

Cranks normally but won't start = the starter is fine. Find which ingredient is missing, prove it with a measurement, and only then replace the part.
=== battery-warning-light | Battery warning light on while driving | The red battery light rarely means the battery itself is bad. It warns that the charging system has stopped working. Here is what it means and how to test the alternator. | Level 2 missions put you in front of cars with a red battery light: a slipping belt, a dead alternator or a broken charging wire.
The red battery-shaped light on the dashboard is one of the most misunderstood warnings. It does **not** usually mean the battery is bad. It means the **charging system** is not charging. The car is now running on whatever energy is left in the battery, and it will eventually stop.

## What the light really monitors

When the engine runs, the **alternator** (often called the dynamo) produces electricity for the whole car and recharges the battery. The battery light comes on when the alternator's output is too low or missing. It is normal for it to glow with the ignition on and the engine off; it should go out within a second or two of starting.

## Common causes

- A broken or slipping **drive belt**, so the alternator does not spin properly.
- A failed **alternator** (worn brushes, faulty voltage regulator, failed diodes).
- A loose or corroded **charging wire** between alternator and battery.
- A blown charging fuse.

## How to test it with a multimeter

1. **Engine off:** measure across the battery. About 12.4–12.6 V is normal.
2. **Engine running at idle:** measure again. A healthy charging system shows roughly **13.8 to 14.7 V**.
3. **Turn on lights, fan and rear demister:** the voltage should stay above about 13.5 V.

| Running voltage | Meaning |
|---|---|
| 13.8–14.7 V | Charging normally |
| 12.4–12.8 V (same as engine off) | Not charging: alternator, belt or wiring |
| Above 15 V | Overcharging: faulty voltage regulator, can damage the battery |

## Check the belt before the alternator

Look at the belt with the engine off. Cracks, glazing, missing ribs or a squeal on start-up all point to the belt or its tensioner. A new alternator will not help if the belt is slipping.

## Why you should act quickly

With no charging, every electrical load drains the battery: ignition, fuel pump, lights, fans. Depending on the battery and the load, you may have anything from a few minutes to about an hour of driving before the engine stops. Switch off unnecessary loads and head straight for a safe place or a workshop.

> Light on + running voltage around 12.5 V = the battery is doing the alternator's job. Replace the battery alone and it will go flat again.
=== engine-overheating | Engine overheating: causes and safe checks | The temperature gauge climbs into the red. Learn the usual causes, from low coolant to a stuck thermostat or a dead fan, and how to check them safely. | Level 5 missions cover overheating: a stuck thermostat, a failed fan relay and a leaking hose.
An overheating engine can be damaged quickly, so this is a fault you should never ignore. Most modern engines run at roughly **90 to 105 °C** coolant temperature. If the gauge climbs well above normal or the red temperature light comes on, stop as soon as it is safe and switch off the engine.

> **Never open the radiator or expansion tank cap on a hot engine.** The coolant is under pressure and can cause serious burns. Wait until the engine is cold.

## How the cooling system works

The **water pump** pushes coolant through the engine, where it picks up heat. The **thermostat** stays closed while the engine is cold, then opens at around 88–95 °C to send coolant through the **radiator**. Air flowing through the radiator, helped by the **cooling fan** at low speed, removes the heat.

## The usual suspects

| Symptom | Likely cause |
|---|---|
| Overheats everywhere, coolant level low | Leak: hose, radiator, water pump seal, head gasket |
| Overheats in traffic, fine on the motorway | Cooling fan not running (fan motor, relay, fuse, sensor) |
| Overheats quickly, top radiator hose stays cool | Thermostat stuck closed |
| Heater blows cold while gauge is hot | Very low coolant or an air pocket |
| Engine takes forever to warm up | Thermostat stuck open (opposite problem) |

## Safe checks you can do

1. **Coolant level** in the expansion tank, with the engine cold.
2. **Look for leaks:** wet patches, white or coloured crusty marks around hoses and the radiator.
3. **Fan test:** let the engine idle and watch whether the fan switches on as the temperature rises. If it never runs, check its fuse and relay first, then the motor.
4. **Hose temperature:** carefully feel the top and bottom radiator hoses once the engine is warm. If the top hose is hot and the bottom one is cold, coolant is not circulating through the radiator.
5. **Live data:** a scan tool shows the coolant temperature the computer is reading. This also helps spot a faulty temperature sensor that reports wrong values.

## Codes that may appear

- `P0128`: coolant temperature below thermostat regulating temperature (often a thermostat stuck open).
- `P0117` / `P0118`: coolant temperature sensor circuit low or high.
- `P0480`: cooling fan control circuit.

## Bottom line

Overheating has a short list of causes. Check coolant level first, then fan operation, then circulation through the thermostat and radiator. Fix the cause, not just the symptom, and always let the engine cool before opening anything.
=== check-engine-light | Check engine light: steady vs flashing | What the amber engine light means, why a flashing light is more urgent, and how to read the codes instead of guessing. | Most game missions start with a scan tool: read the code, then prove it with measurements.
The amber engine-shaped light is officially called the **malfunction indicator lamp (MIL)**. It comes on when the engine control unit detects a fault that could affect emissions or engine running. It does not tell you what the fault is, only that a **diagnostic trouble code** has been stored.

## Normal behaviour

With the ignition on and the engine off, the light should glow as a bulb check. Once the engine starts, it should go out within a few seconds. If it never lights during the bulb check, the bulb or its circuit may be faulty.

## Steady vs flashing

| Light | What it means | What to do |
|---|---|---|
| **Steady** | A fault has been detected and a code stored | Drive gently and get the codes read soon |
| **Flashing** | A severe misfire is happening right now | Reduce speed and load, and stop driving as soon as safely possible |

A flashing light usually means unburnt fuel is going into the exhaust. This can overheat and destroy the catalytic converter, an expensive part. Take it seriously.

## Read the code instead of guessing

An OBD-II scan tool plugs into a 16-pin socket, usually under the dashboard on the driver's side. It shows codes such as `P0301`. The code tells you **which system** failed a test, not always **which part** is broken. For example, `P0171` (system too lean) can come from a vacuum leak, a dirty air-flow sensor, low fuel pressure or a leaking exhaust before the oxygen sensor.

## A sensible order of work

1. Read and write down all codes, including stored and pending ones.
2. Look at the **freeze frame** data: speed, temperature and load when the fault happened.
3. Check the simple things linked to the code: connectors, vacuum hoses, fuses.
4. Measure the suspected part (voltage, resistance, pressure) before replacing it.
5. Clear the codes only after the repair, then test drive and re-check.

> Clearing a code without fixing the cause only turns the light off for a while. It also erases the information a technician needs.

## Common examples

- `P0300`–`P0306`: misfire (random or on a specific cylinder).
- `P0171`: lean mixture.
- `P0420`: catalytic converter efficiency below threshold.
- `P0128`: engine not reaching temperature (thermostat).
- `P0562`: system voltage low (charging or battery problem).
=== engine-misfire | Engine misfire and rough idle (P0300) | Shaking at idle, loss of power or a flashing engine light? Learn what a misfire is, why codes P0300–P0306 appear and how to find the cylinder and the cause. | Ignition missions in the game include a failed coil and a worn spark plug that cause misfires on one cylinder.
A **misfire** happens when one or more cylinders do not burn their fuel properly. You feel it as shaking at idle, stumbling under acceleration or a lack of power. The engine computer detects misfires by watching tiny changes in crankshaft speed, and stores codes from `P0300` to `P0306` (or higher on engines with more cylinders).

## Reading the code

- `P0300`: **random or multiple** misfires. Often a cause that affects all cylinders: fuel pressure, vacuum leak, air-flow sensor.
- `P0301`–`P0306`: misfire on **cylinder 1 to 6**. Usually a part that belongs to that one cylinder: its spark plug, coil, injector or compression.

## The three possible causes

Like any combustion problem, a misfire comes down to **spark**, **fuel** or **compression** in that cylinder.

| Cause | Examples |
|---|---|
| Spark | Worn or cracked spark plug, failed ignition coil, damaged plug lead |
| Fuel | Clogged or stuck injector, low fuel pressure (usually all cylinders) |
| Air / compression | Vacuum leak near one cylinder, burnt valve, worn piston rings |

## The swap test

On engines with one coil per cylinder, a simple test is to **swap the coil** from the misfiring cylinder with a neighbouring one, clear the codes and drive again. If the misfire moves (for example from `P0302` to `P0303`), the coil is faulty. If it stays on the same cylinder, check the spark plug next, then the injector.

## What to measure

- **Spark plug:** remove and inspect. Look for a worn electrode, wrong gap, cracks in the ceramic or oil and carbon deposits.
- **Coil:** check its power supply with the ignition on, and its resistance if your manual gives values.
- **Injector:** check its resistance (often around 11–16 Ω on high-impedance injectors) and listen for clicking with a mechanic's stethoscope.
- **Compression:** if spark and fuel are fine, a compression test tells you about the mechanical health of the cylinder.

## Don't keep driving on a severe misfire

When the check-engine light **flashes**, unburnt fuel is reaching the catalytic converter and can overheat it. Reduce load and get it checked as soon as possible.

> A misfire code tells you where to look, not what to buy. Prove the fault before replacing parts.
=== obd2-codes-explained | OBD-II trouble codes explained | What do codes like P0301 or P0420 mean? Learn how an OBD-II code is built, the difference between generic and manufacturer codes, and how to use them properly. | The scan tool in Easy Garage plugs into the OBD socket and shows real generic codes such as P0301 and P0562.
Every car sold in many markets since the late 1990s and 2000s has an **OBD-II** (on-board diagnostics) system. When the engine computer detects a problem, it stores a five-character **diagnostic trouble code (DTC)** that a scan tool can read.

## Where is the socket?

The OBD-II socket is a 16-pin connector, usually under the dashboard near the steering column on the driver's side. Plug in a scan tool with the ignition on.

## How a code is built

Take `P0301` as an example:

| Character | Meaning | Example |
|---|---|---|
| 1st letter | System: **P** powertrain, **B** body, **C** chassis, **U** network | P = engine/transmission |
| 1st digit | **0** generic (same meaning on all cars), **1** manufacturer-specific | 0 = generic |
| 2nd digit | Sub-system, e.g. 1–2 fuel and air, 3 ignition/misfire, 4 emissions, 5 speed/idle, 6 computer | 3 = ignition |
| Last two digits | The specific fault | 01 = cylinder 1 |

So `P0301` means: generic powertrain code, ignition system, misfire detected on cylinder 1.

## Common generic codes

| Code | Meaning |
|---|---|
| `P0171` | System too lean, bank 1 |
| `P0300` | Random/multiple cylinder misfire |
| `P0335` | Crankshaft position sensor circuit |
| `P0420` | Catalyst efficiency below threshold, bank 1 |
| `P0128` | Coolant below thermostat regulating temperature |
| `P0562` | System voltage low |

## Current, pending and stored

- **Current / confirmed** codes usually turn on the check-engine light.
- **Pending** codes are faults seen once that need to repeat before they are confirmed.
- **Freeze frame** data records conditions (speed, temperature, load) at the moment the code was stored. It is very useful for reproducing the fault.

## How to use codes properly

A code is the start of the diagnosis, not the end. It tells you which test the computer failed. For example, `P0335` could be the crank sensor, its connector, its wiring or even a damaged reluctor ring. Use the code to choose **what to measure**, then confirm the fault with a multimeter, live data or a pressure gauge.

> Write down every code before clearing anything, and always re-scan after the repair.
=== dashboard-warning-lights | Dashboard warning lights: what each colour means | Red, amber and green lights on the dashboard mean very different things. Here are the most important ones and what to do when they come on. | In the game's Dash window, all lamps light up with the ignition on, then the warning for the real fault stays lit.
Dashboard lights follow a simple traffic-light logic. Learning it lets you decide in seconds whether to stop now or book a check later.

## The colour code

| Colour | Meaning | Action |
|---|---|---|
| **Red** | Serious problem or safety issue | Stop as soon as it is safe |
| **Amber / yellow** | Fault detected or service needed | Drive carefully and get it checked soon |
| **Green / blue** | Information only (lights on, cruise control) | No action |

## The bulb check

With the ignition on and the engine off, most lights glow together for a moment. This proves the bulbs work. After the engine starts, they should all go out. A light that never comes on during this check cannot warn you later.

## Red lights you must not ignore

- **Oil pressure (oil can):** the engine is not getting oil pressure. Stop the engine immediately; driving on can destroy it in minutes. Check the oil level when the engine is off.
- **Coolant temperature (thermometer):** the engine is overheating. Stop safely and let it cool before checking coolant.
- **Battery:** the charging system is not working. You are running on battery power only.
- **Brake system (circle with "!"):** low brake fluid or a brake system fault, or the parking brake is on.
- **Airbag / SRS:** the airbag system has a fault and may not deploy.

## Common amber lights

- **Check engine:** an engine or emissions fault; flashing means a severe misfire.
- **ABS:** anti-lock braking is disabled; normal brakes still work.
- **Low fuel**, **tyre pressure (TPMS)**, **power steering (EPS)** and **traction control**.

## What to do when a light appears

1. Note the colour and whether it is steady or flashing.
2. For red lights, find a safe place to stop.
3. Check the simple things first: fluid levels, the parking brake, the fuel cap after refuelling.
4. Read the codes with a scan tool for amber engine and ABS lights.

> One light rarely tells the whole story. Combine it with what you hear, feel and measure.
=== how-to-test-car-battery | How to test a car battery with a multimeter | A simple three-step battery test: resting voltage, cranking voltage and charging voltage. Includes a table of readings and what they mean. | The battery and charging missions in Level 2 are solved with exactly these three readings.
A digital multimeter is the most useful tool for battery and charging problems. With three readings you can tell whether the battery is charged, whether it can deliver power, and whether the car is charging it.

## Set up the meter

- Turn the dial to **DC volts (V⎓)**, 20 V range if it is not auto-ranging.
- Red lead on the **positive (+)** battery post, black lead on the **negative (−)** post.
- Touch the lead tips to the metal posts, not to the clamps, for an accurate reading.

## Test 1: Resting voltage (engine off)

Let the car sit for at least an hour so the reading is not boosted by recent charging.

| Reading | State of charge |
|---|---|
| 12.6 V or more | About 100% |
| 12.4 V | About 75% |
| 12.2 V | About 50% |
| 12.0 V or less | Discharged; recharge before judging the battery |

## Test 2: Cranking voltage

Keep the meter connected and have someone crank the engine for a few seconds. A healthy battery stays **above about 9.6–10 V**. If the voltage drops far below that, the battery cannot deliver enough current, or a connection is poor.

## Test 3: Charging voltage (engine running)

With the engine idling, the reading should rise to roughly **13.8–14.7 V**. Turn on headlights and the fan; it should stay above about 13.5 V.

| Running reading | Meaning |
|---|---|
| 13.8–14.7 V | Charging correctly |
| Below 13 V | Not charging: alternator, belt, fuse or wiring |
| Above 15 V | Overcharging: regulator fault |

## Putting the results together

- Low resting voltage, good charging: the battery was drained (lights left on, short trips, parasitic drain) or is ageing.
- Good resting voltage, big drop when cranking: weak battery or poor connection.
- Good battery, running voltage the same as resting: the alternator is not charging.

> A battery that has been deeply discharged should be fully recharged and tested again before you decide it is dead.

## Safety

Batteries contain acid and can release hydrogen gas. Do not create sparks near the battery, protect your eyes, and never let a metal tool bridge the two posts.
=== bad-ground-voltage-drop | Bad grounds and voltage drop: the hidden electrical fault | Corroded grounds and loose connectors cause strange, intermittent problems. Learn the voltage-drop test, the fastest way to find a bad connection. | Several game missions hide a bad ground or a corroded connector; the voltage-drop test is how you find them.
Many electrical faults are not caused by a failed part, but by a **bad connection**: a corroded ground strap, a loose terminal or a damaged wire. These faults are tricky because a simple voltage check with no load often looks normal.

## Why a bad connection fools you

Electricity needs a complete loop: from the battery, through the switch and the component, and back to the battery through the **ground** (the engine block and body). A corroded joint adds **resistance**. With no current flowing, you still read 12 V across it. But when a motor or bulb draws current, that resistance "steals" part of the voltage, and the component gets too little.

## The voltage-drop test

Instead of measuring voltage to ground, you measure **across a part of the circuit while it is working**.

1. Switch the circuit on (for example, crank the engine or turn on the fan).
2. Put the meter leads on both ends of the wire or connection you suspect.
3. Read the voltage. That is how much is being lost in that section.

| Section tested (under load) | Acceptable drop |
|---|---|
| Battery negative to engine block (while cranking) | Less than about 0.2–0.3 V |
| Battery positive to starter terminal (while cranking) | Less than about 0.5 V |
| Across a single connector or switch | Less than about 0.1–0.2 V |

Anything much higher points to a bad cable, corroded terminal or loose bolt in that section.

## Typical symptoms of a bad ground

- Slow cranking even with a good battery.
- Dim or flickering lights, gauges that jump.
- Several unrelated systems acting strangely at the same time.
- Sensor readings that are wrong, causing running problems and odd codes.

## Fuses and relays

While you are in the circuit, check the fuse with the meter, not just by eye: with power on, you should read battery voltage on **both** sides of a good fuse. For a relay, listen and feel for a click when it is switched, then check that power actually comes out of its output terminal.

> Clean, tight connections are as important as good parts. A five-minute voltage-drop test can save an expensive and unnecessary replacement.
