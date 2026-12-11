import cocotb
from cocotb.clock import Clock
from cocotb.triggers import RisingEdge, FallingEdge, Timer


@cocotb.test()
async def test_project(dut):

    dut._log.info("Starting 4-bit counter test")

    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    dut.rst_n.value = 0

    # set clock frequency to 100 kHz
    clock = Clock(dut.clk, 10, units="us")
    cocotb.start_soon(clock.start())

    # initialize counter using reset
    await RisingEdge(dut.clk)
    await Timer(1, units="us")

    assert int(dut.uo_out.value) == 0

    await FallingEdge(dut.clk)

    # release reset and enable counting
    dut.rst_n.value = 1
    dut.ui_in.value = 1

    # verify counting and rollover
    for cycle in range(20):

        await RisingEdge(dut.clk)
        await Timer(1, units="us")

        expected = (cycle + 1) % 16
        actual = int(dut.uo_out.value)

        dut._log.info(
            f"Cycle {cycle + 1}: "
            f"Expected={expected}, Actual={actual}"
        )

        assert actual == expected

    # disable counter and verify hold
    await FallingEdge(dut.clk)

    dut.ui_in.value = 0

    for _ in range(4):

        await RisingEdge(dut.clk)
        await Timer(1, units="us")

        assert int(dut.uo_out.value) == 4

    # verify reset after counting
    await FallingEdge(dut.clk)

    dut.rst_n.value = 0

    await RisingEdge(dut.clk)
    await Timer(1, units="us")

    assert int(dut.uo_out.value) == 0

    dut._log.info("All counter tests passed")
