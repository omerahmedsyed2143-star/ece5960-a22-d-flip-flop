## How it works

This circuit is a rising-edge D flip-flop with an asynchronous,
active-low reset. It stores one bit of data.

When rst_n is low, Q becomes zero regardless of D or the clock.
When rst_n is high, Q captures D on each rising clock edge.
Between rising edges, Q retains its stored value.

Releasing reset while the clock stays high leaves Q at zero
until the next rising clock edge.

| Signal | Tiny Tapeout pin | Function |
|--------|-----------------|----------|
| D | ui_in[0] | Data input |
| CLK | clk | Rising-edge clock input |
| RST_N | rst_n | Asynchronous active-low reset |
| Q | uo_out[0] | Stored data output |

Unused output bits are driven low.
The bidirectional output enables are held low.

## How to test

Check the flip-flop against the following state table.
X means the input can have either value.

| RST_N | Clock condition | D | Next Q |
|-------|-----------------|---|--------|
| 0 | Any | X | 0 |
| 1 | Rising edge | 0 | 0 |
| 1 | Rising edge | 1 | 1 |
| 1 | No rising edge | X | Previous Q |

The project declares a nominal clock frequency of 10 MHz,
corresponding to a 100 ns period.

The cocotb test applies 20 conditions, each lasting 50 ns,
for a total simulation time of 1000 ns. It deliberately
pauses the clock to check holding and asynchronous reset.

The test verifies capture of both zero and one, holding
when D changes between rising edges, holding on falling
edges, reset priority, and reset assertion while the clock
is held high or low. It also checks that releasing reset
alone does not capture D.

## External hardware

None is required for simulation.
