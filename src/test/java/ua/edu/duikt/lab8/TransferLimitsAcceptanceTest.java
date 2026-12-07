package ua.edu.duikt.lab8;

import org.junit.jupiter.api.BeforeAll;
import org.junit.jupiter.api.Test;
import ua.vendor.limits.Transfer;
import ua.vendor.limits.TransferLimits;
import ua.vendor.limits.Vendor;

import java.time.Clock;
import java.time.Instant;
import java.time.LocalDate;
import java.time.ZoneId;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class TransferLimitsAcceptanceTest {
    private static final ZoneId KYIV = ZoneId.of("Europe/Kyiv");
    private static final LocalDate TODAY = LocalDate.of(2001, 2, 4);
    private static final Clock TEST_CLOCK = Clock.fixed(
            Instant.parse("2001-02-03T22:15:00Z"), KYIV);
    private static TransferLimits policy;

    @BeforeAll
    static void selectBuild() {
        int build = Integer.getInteger("build", 1);
        policy = Vendor.build(build, TEST_CLOCK);
    }

    @Test
    void acceptsSmallPositiveTransferWithNoHistory() {
        assertTrue(policy.allowed(0.01, List.of()));
    }

    @Test
    void rejectsZeroAmountAsInvalid() {
        assertThrows(IllegalArgumentException.class, () -> policy.allowed(0.0, List.of()));
    }

    @Test
    void rejectsNegativeAmountAsInvalid() {
        assertThrows(IllegalArgumentException.class, () -> policy.allowed(-0.01, List.of()));
    }

    @Test
    void rejectsNullHistoryAsInvalid() {
        assertThrows(IllegalArgumentException.class, () -> policy.allowed(10.0, null));
    }

    @Test
    void acceptsTransferAtPerTransferLimit() {
        assertTrue(policy.allowed(20_000.0, List.of()));
    }

    @Test
    void rejectsTransferAbovePerTransferLimit() {
        assertFalse(policy.allowed(20_000.01, List.of()));
    }

    @Test
    void acceptsDailyTotalExactlyAtLimit() {
        List<Transfer> history = List.of(
                transfer(TODAY, 15_000.0), transfer(TODAY, 15_000.0));
        assertTrue(policy.allowed(20_000.0, history));
    }

    @Test
    void rejectsDailyTotalAboveLimit() {
        List<Transfer> history = List.of(
                transfer(TODAY, 15_000.0), transfer(TODAY, 15_000.01));
        assertFalse(policy.allowed(20_000.0, history));
    }

    @Test
    void ignoresTransfersFromPreviousKyivDateAcrossUtcMidnight() {
        List<Transfer> history = List.of(
                new Transfer(Instant.parse("2001-02-03T21:59:59Z"), 20_000.0),
                new Transfer(Instant.parse("2001-02-03T21:59:59Z"), 20_000.0),
                new Transfer(Instant.parse("2001-02-03T21:59:59Z"), 1.0));
        assertTrue(policy.allowed(10_001.0, history));
    }

    private static Transfer transfer(LocalDate day, double amount) {
        return new Transfer(day.atTime(12, 0).atZone(KYIV).toInstant(), amount);
    }
}
