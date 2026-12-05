import cocotb
from cocotb.triggers import Timer


@cocotb.test()
async def test_d_flip_flop(dut):
    dut.ena.value = 1
    dut.uio_in.value = 0

    # Each row contains clk, D, rst_n, and expected Q.
    # Each condition lasts 50 ns.
    test_vectors = [
        (0, 0, 0, 0),  # Reset clears Q.
        (0, 1, 0, 0),  # D cannot override reset.
        (1, 1, 0, 0),  # Reset overrides a rising clock edge.
        (0, 1, 1, 0),  # Release reset without a rising edge.
        (1, 1, 1, 1),  # Rising edge captures D = 1.
        (1, 0, 1, 1),  # Changing D while clock is high holds Q.
        (0, 0, 1, 1),  # Falling edge holds Q.
        (1, 0, 1, 0),  # Rising edge captures D = 0.
        (1, 1, 1, 0),  # Changing D alone holds Q.
        (0, 1, 1, 0),  # Falling edge still holds Q.
        (1, 1, 1, 1),  # Rising edge captures D = 1 again.
        (1, 1, 0, 0),  # Reset clears Q while clock stays high.
        (1, 1, 1, 0),  # Releasing reset alone does not capture D.
        (0, 1, 1, 0),  # Falling edge after reset holds Q.
        (1, 1, 1, 1),  # Next rising edge captures D.
        (0, 1, 1, 1),  # Falling edge holds Q = 1.
        (0, 1, 0, 0),  # Reset also clears Q while clock is low.
        (0, 0, 1, 0),  # Release reset with D = 0.
        (1, 0, 1, 0),  # Rising edge captures D = 0.
        (0, 0, 1, 0),  # Final falling edge holds Q.
    ]

    for step, (clock, d, reset_n, expected_q) in enumerate(test_vectors):
        dut.rst_n.value = reset_n
        dut.ui_in.value = d
        dut.clk.value = clock
        await Timer(50, unit="ns")

        actual = int(dut.uo_out.value)
        assert actual == expected_q, (
            f"Step {step}: clk={clock}, D={d}, rst_n={reset_n}, "
            f"expected Q={expected_q}, got output={actual:08b}"
        )
        assert int(dut.uio_out.value) == 0
        assert int(dut.uio_oe.value) == 0

        dut._log.info(
            f"PASS step {step}: clk={clock}, D={d}, "
            f"rst_n={reset_n}, Q={actual & 1}"
        )
