<p align="right"><a href="wiring.zh.md"><img src="../docs/assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<sub>[🏠 Home](../README.md) › [🔌 Hardware](README.md) › 🧵 Wiring</sub>

# 🧵 Wiring

Ten thin wires carry commands from the Raspberry Pi to the motor driver. This page is enough to plug them all back in from zero.

> [!CAUTION]
> **Turn everything off first:** main motor switch off or battery unplugged, and the Raspberry Pi shut down and unplugged. The two `V` wires go to **3.3 V** (pins 1 and 17), **never** to the 5 V pins 2 and 4.

## 📋 The ten wires

The driver's connector has two rows of five pins. Each row controls one side of the car.

| Side | Label on the driver | Job | Raspberry Pi pin | GPIO number |
| --- | :-: | --- | :-: | :-: |
| 🟦 **Left wheels**<br>lower row, channel 1 | `V` | Power for the driver's signal side | **17** | 3.3 V |
| | `P1` | Speed | **32** | 12 |
| | `A1` | Direction A | **16** | 23 |
| | `B1` | Direction B | **18** | 24 |
| | `G` | Ground (common reference) | **34** | GND |
| 🟧 **Right wheels**<br>upper row, channel 2 | `V` | Power for the driver's signal side | **1** | 3.3 V |
| | `P2` | Speed | **33** | 13 |
| | `A2` | Direction A | **29** | 5 |
| | `B2` | Direction B | **31** | 6 |
| | `G` | Ground (common reference) | **39** | GND |

"Pin" is the position on the board. "GPIO number" is the name the [code](../software/driving/README.md) uses. Match wires by the label printed on the driver, not by color: colors were never recorded.

## 📍 Where the pins are

Pin 1 is at the end **farthest from the USB and network ports**. Running `pinout` on the Raspberry Pi shows the same map.

<table>
  <tr><th colspan="4" align="center">▲ Pin 1 end · away from the USB ports</th></tr>
  <tr><th align="right">Inner row · odd</th><th align="center">Pin</th><th align="center">Pin</th><th align="left">Outer row · board edge · even</th></tr>
  <tr><td align="right">🟧 <b>V</b> <sub>3.3 V</sub></td><td align="center"><kbd>1</kbd></td><td align="center">2</td><td>⚠️ <b>5 V</b></td></tr>
  <tr><td align="right"><sub>GPIO2</sub></td><td align="center"><sub>3</sub></td><td align="center">4</td><td>⚠️ <b>5 V</b></td></tr>
  <tr><td align="right"><sub>GPIO3</sub></td><td align="center"><sub>5</sub></td><td align="center"><sub>6</sub></td><td><sub>GND</sub></td></tr>
  <tr><td align="right"><sub>GPIO4</sub></td><td align="center"><sub>7</sub></td><td align="center"><sub>8</sub></td><td><sub>GPIO14</sub></td></tr>
  <tr><td align="right"><sub>GND</sub></td><td align="center"><sub>9</sub></td><td align="center"><sub>10</sub></td><td><sub>GPIO15</sub></td></tr>
  <tr><td align="right"><sub>GPIO17</sub></td><td align="center"><sub>11</sub></td><td align="center"><sub>12</sub></td><td><sub>GPIO18</sub></td></tr>
  <tr><td align="right"><sub>GPIO27</sub></td><td align="center"><sub>13</sub></td><td align="center"><sub>14</sub></td><td><sub>GND</sub></td></tr>
  <tr><td align="right"><sub>GPIO22</sub></td><td align="center"><sub>15</sub></td><td align="center"><kbd>16</kbd></td><td>🟦 <b>A1</b> <sub>GPIO23</sub></td></tr>
  <tr><td align="right">🟦 <b>V</b> <sub>3.3 V</sub></td><td align="center"><kbd>17</kbd></td><td align="center"><kbd>18</kbd></td><td>🟦 <b>B1</b> <sub>GPIO24</sub></td></tr>
  <tr><td align="right"><sub>GPIO10</sub></td><td align="center"><sub>19</sub></td><td align="center"><sub>20</sub></td><td><sub>GND</sub></td></tr>
  <tr><td align="right"><sub>GPIO9</sub></td><td align="center"><sub>21</sub></td><td align="center"><sub>22</sub></td><td><sub>GPIO25</sub></td></tr>
  <tr><td align="right"><sub>GPIO11</sub></td><td align="center"><sub>23</sub></td><td align="center"><sub>24</sub></td><td><sub>GPIO8</sub></td></tr>
  <tr><td align="right"><sub>GND</sub></td><td align="center"><sub>25</sub></td><td align="center"><sub>26</sub></td><td><sub>GPIO7</sub></td></tr>
  <tr><td align="right"><sub>GPIO0</sub></td><td align="center"><sub>27</sub></td><td align="center"><sub>28</sub></td><td><sub>GPIO1</sub></td></tr>
  <tr><td align="right"><sub>GPIO5</sub> <b>A2</b> 🟧</td><td align="center"><kbd>29</kbd></td><td align="center"><sub>30</sub></td><td><sub>GND</sub></td></tr>
  <tr><td align="right"><sub>GPIO6</sub> <b>B2</b> 🟧</td><td align="center"><kbd>31</kbd></td><td align="center"><kbd>32</kbd></td><td>🟦 <b>P1</b> <sub>GPIO12</sub></td></tr>
  <tr><td align="right"><sub>GPIO13</sub> <b>P2</b> 🟧</td><td align="center"><kbd>33</kbd></td><td align="center"><kbd>34</kbd></td><td>🟦 <b>G</b> <sub>GND</sub></td></tr>
  <tr><td align="right"><sub>GPIO19</sub></td><td align="center"><sub>35</sub></td><td align="center"><sub>36</sub></td><td><sub>GPIO16</sub></td></tr>
  <tr><td align="right"><sub>GPIO26</sub></td><td align="center"><sub>37</sub></td><td align="center"><sub>38</sub></td><td><sub>GPIO20</sub></td></tr>
  <tr><td align="right"><sub>GND</sub> <b>G</b> 🟧</td><td align="center"><kbd>39</kbd></td><td align="center"><sub>40</sub></td><td><sub>GPIO21</sub></td></tr>
  <tr><th colspan="4" align="center">▼ USB and Ethernet end</th></tr>
</table>

**Memory aid:** 🟧 the right side uses only the inner row (1, 29, 31, 33, 39). 🟦 The left side uses the outer row (16, 18, 32, 34), plus pin 17.

## ✅ After plugging in

1. Count **exactly ten** wires, with nothing on the 5 V pins 2 and 4.
2. Lift all four wheels and switch on.
3. Run these [checks](../software/driving/README.md) in order: `test_motor_channel1.py` (left wheels forward), `test_motor_channel2.py` (right wheels forward), `test_all_motors.py` (all wheels).

| What you see | Most likely cause |
| --- | --- |
| The other side moves | The two rows are swapped |
| Correct side, wrong direction | `A` and `B` are swapped on that side |
| Nothing moves, no sound | A loose `V` or `G` wire, or no motor power, for example a [loose fuse](../docs/journal/pitfalls/loose-fuse-holder.md) |

## 🔁 Which signals make which movement

| Movement | A1 | B1 | A2 | B2 |
| --- | :-: | :-: | :-: | :-: |
| Stop | off | off | off | off |
| Forward | off | **on** | **on** | off |
| Backward | **on** | off | off | **on** |
| Spin left | **on** | off | **on** | off |
| Spin right | off | **on** | off | **on** |

All five were tested on the real car at 30% speed. Forward looks opposite on the two sides because the left and right motors are mounted facing opposite ways.

## 📝 What is confirmed

The six signal wires were verified by driving. The four `V` and `G` wires come from the record of the day they were plugged in, and the 3.3 V supply has not been checked with a meter. Until September 12, 2026 this page wrongly listed only seven wires: [how that happened](../docs/journal/pitfalls/control-wiring-recorded-as-seven-wires.md).
