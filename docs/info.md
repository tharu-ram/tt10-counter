## How it works

The 4-bit digital counter is a synchronous sequential
logic circuit that counts from 0 to 15.

The counter increments on every rising edge of the
clock when the enable input is high.

When enable is low, the counter retains its previous
value. When the active-low reset is asserted, the
counter resets to zero on the next rising clock edge.

After reaching 15, the counter rolls over to zero.

## How to test

1. Set reset low and apply a rising clock edge.
2. Verify that the counter output is zero.
3. Release reset and set enable high.
4. Apply clock pulses and observe the output.
5. Verify counting from 0 to 15.
6. Verify rollover from 15 to 0.
7. Set enable low and verify that the count holds.
8. Assert reset and verify that the output returns to zero.

| Reset_n | Enable | Operation |
|---------|--------|-----------|
| 0       | X      | Reset     |
| 1       | 0      | Hold      |
| 1       | 1      | Increment |

## External hardware

NONE

## Pinout

### Inputs

| Pin   | Name   |
|-------|--------|
| ui[0] | Enable |
| ui[1] |        |
| ui[2] |        |
| ui[3] |        |
| ui[4] |        |
| ui[5] |        |
| ui[6] |        |
| ui[7] |        |

### Outputs

| Pin   | Name     |
|-------|----------|
| uo[0] | Count[0] |
| uo[1] | Count[1] |
| uo[2] | Count[2] |
| uo[3] | Count[3] |
| uo[4] |          |
| uo[5] |          |
| uo[6] |          |
| uo[7] |          |

The clock and reset use the dedicated clk and rst_n
ports of the Tiny Tapeout interface.
