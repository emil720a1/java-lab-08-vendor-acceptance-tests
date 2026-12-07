# Vendor Acceptance Testing | Lab 8, Variant 4

Black-box acceptance suite for a vendor transfer policy. The implementation is supplied as a JAR; the tests use only the assignment specification and the public API.

## Specification under test

- A transfer amount must be positive and no greater than UAH 20,000.
- The sum of transfers on the current Kyiv calendar date, including the proposed transfer, must not exceed UAH 50,000.
- Transfers dated before the current Kyiv calendar date are excluded from that daily sum.
- A non-positive amount or a missing history list must throw `IllegalArgumentException`.

## Test design

The JUnit 5 suite contains nine deterministic acceptance tests, including lower and upper boundaries, exact and exceeded daily totals, invalid input, and a Kyiv date transition around UTC midnight. All calls to the vendor API receive a fixed `Clock` in `Europe/Kyiv`; test outcomes do not depend on the workstation clock, default timezone, or test order.

The candidate implementations were evaluated without reading or decompiling their code. Candidate build 5 passed all nine tests. Builds 1, 2, 3, 4, and 6 failed one or more acceptance checks. Detailed results and defect descriptions are in [`ЛР_8_Бондаренко.pdf`](ЛР_8_Бондаренко.pdf); raw Maven output is in `evidence/`.

## Prerequisites

- JDK 21 or newer
- Maven 3.9 or newer
- The supplied `vendor/v4-vendor.jar`

## Install the assignment JAR into the local Maven repository

```bash
mvn install:install-file \
  -Dfile=vendor/v4-vendor.jar \
  -DgroupId=ua.vendor \
  -DartifactId=vendor \
  -Dversion=1.0 \
  -Dpackaging=jar
```

## Run the suite against a candidate build

```bash
mvn test -Dbuild=5
```

Set `build` to a number from 1 to 6. If omitted, build 1 is selected.

## Project structure

```text
vendor/v4-vendor.jar
src/test/java/ua/edu/duikt/lab8/TransferLimitsAcceptanceTest.java
evidence/build-1.log ... evidence/build-6.log
ЛР_8_Бондаренко.pdf
pom.xml
```

## Acceptance result

**Recommended candidate: build 5.** It is the only candidate that passed all nine checks covering the stated rules and boundary conditions. This result is limited to the documented acceptance criteria and the test inputs included in this project.
