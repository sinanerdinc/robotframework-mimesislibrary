# Release Notes — Unreleased

Summary of the upgrade to Mimesis 22.2.0 and the keyword parity work.

**This release contains breaking changes.** Keywords were removed and one was renamed, so check the [Removed](#removed) and [Renamed](#renamed) sections before upgrading.

## Overview

| | Before | After |
|---|---|---|
| Minimum `mimesis` | `>= 18.0` | `>= 22.2` |
| Keywords (`fake_*`) | 144 | 196 (+63, −11) |
| Unit tests (pytest) | 74 | 151 |
| Acceptance tests (Robot Framework) | 59 | 210 |

## Breaking Changes

### Dependency

- `mimesis` minimum version raised from `18.0` to `22.2`.

### Removed

These keywords depended on Mimesis APIs that were removed in 20.0 / 21.0, or they returned unrelated data. They have no direct replacement.

| Keyword | Reason | Alternative |
|---|---|---|
| `Fake Century` | Removed from Mimesis (`Datetime.century`) | None |
| `Fake PayPal URL` | Removed from Mimesis (`Payment.paypal`) | `Fake URL` |
| `Fake Stock Image URL` | Method never existed in Mimesis | `Fake URL` |
| `Fake Political Views` | Removed from Mimesis; returned an occupation | None |
| `Fake Worldview` | Removed from Mimesis; returned a nationality | None |
| `Fake Measure Unit` | Removed from Mimesis (`Science.measure_unit`) | None |
| `Fake Currency Name` | No Mimesis equivalent; returned a currency symbol | `Fake Currency Symbol`, `Fake Currency Code` |
| `Fake Swear Word` | No Mimesis equivalent; returned an ordinary word | `Fake Word` |
| `Fake Graphics Processor` | Identical to `Fake GPU` | `Fake GPU` |
| `Fake VIN` | Mimesis has no VIN; the method returned a short country registration code (1–4 characters) | `Fake Vehicle Registration Code` |

### Renamed

| Old keyword | New keyword | Notes |
|---|---|---|
| `Fake VIN` | `Fake Vehicle Registration Code` | Returns a short registration code, not a 17-character VIN. |
| Text provider title | `Fake Text Title` | The Text provider title was never reachable: the Person `Fake Title` shadowed it. `Fake Title` still returns a person title and is unchanged. |

## Added

### New keywords (63)

- **Address:** `Fake Secondary Address`, `Fake Country Emoji Flag`, `Fake Default Country`, `Fake IATA Code`, `Fake ICAO Code`, `Fake Postal Code`, `Fake Federal Subject`, `Fake Prefecture`, `Fake Province`, `Fake Region`
- **Person:** `Fake Patronymic`, `Fake Birthdate`, `Fake Gender Code`, `Fake Gender Symbol`, `Fake Identifier`
- **Internet:** `Fake IPv4 CIDR`, `Fake IPv6 CIDR`, `Fake Cloud Region`, `Fake ASN`, `Fake Content Type`, `Fake DSN`, `Fake Public DNS`, `Fake HTTP Request Headers`, `Fake HTTP Response Headers`, `Fake Query Parameters`, `Fake Query String`, `Fake Special IPv4`, `Fake Top Level Domain`, `Fake URI`, `Fake URL Path`
- **Datetime:** `Fake Past Date`, `Fake Future Date`, `Fake Past Datetime`, `Fake Future Datetime`, `Fake Day Of Month`, `Fake GMT Offset`, `Fake Duration`, `Fake Formatted Date`, `Fake Formatted Datetime`, `Fake Formatted Time`, `Fake Timestamp`, `Fake Week Date`
- **Cryptographic:** `Fake JWT`, `Fake API Key`, `Fake Certificate Fingerprint`, `Fake Hash`, `Fake Mnemonic Phrase`
- **Finance:** `Fake Company`, `Fake Company Type`, `Fake Stock Exchange`, `Fake Cryptocurrency ISO Code`, `Fake Price In BTC`
- **Payment:** `Fake CID`, `Fake Credit Card Owner`
- **Text:** `Fake Level`, `Fake Text Title`
- **Numeric:** `Fake Complexes`, `Fake Decimals`, `Fake Matrix`, `Fake Increment`
- **Hardware:** `Fake Generation`
- **Development:** `Fake Stage`
- **Transport:** `Fake Vehicle Registration Code`

### New parameters on existing keywords

- `Fake Phone Number` — `e164=True` returns E.164 format (e.g. `+908724467008`).
- `Fake Price` — `precision` and `as_decimal`. Returns `float` by default, `Decimal` when `as_decimal=True`.
- `Fake Domain Name` — `tld_type` (`GTLD`, `CCTLD`, `GEOTLD`, `UTLD`, `STLD`).
- `Fake Hash` — `algorithm`, including the new `SHA3_*` and `SHAKE*` algorithms.

## Fixed

- **Seeded locale overrides repeated the same value.** Calls such as `Fake First Name    locale=TR` restarted the RNG on every call when a seed was set. Locale providers are now cached, so seeded sequences advance. `Set Seed` clears the cache, so reproducibility is kept.
- **`Fake Age` and `Fake Chemical Element` repeated the same value with a seed.** Fixed by the same change.
- **Keywords that raised `AttributeError`:**
  - `Fake Emoji`
  - `Fake GPU`
  - `Fake Users Path`
- **`Fake Domain Name` ignored `tld_type`.** It now uses the requested TLD category.
- **Incorrect docstrings:**
  - Credit card network names (`MASTER_CARD`, `AMERICAN_EXPRESS`; `DISCOVER` does not exist).
  - Credit card expiry format is `MM/YYYY`.
  - `Fake Password` with `hashed=True` returns a SHA-256 digest, not MD5.
  - `Fake Height` returns metres without a unit suffix.
  - `Fake Certificate Fingerprint` accepts only `sha256` and `sha1`.

## Notes

- `Fake Past Datetime`, `Fake Future Datetime`, `Fake Past Date` and `Fake Future Date` accept a `timezone` argument for the datetime variants. That argument needs the `pytz` package, which is not a runtime dependency. Install it with `pip install pytz` when you use `timezone`.
- `Fake Duration` returns the duration in seconds as a `float`, not a `timedelta`.
- `Fake Decimals` returns a list of strings, consistent with `Fake Decimal Number`.
- `Fake URI` with `subdomains` picks one of the given subdomains at random.
- Some Mimesis datasets contain values that are not strictly well-formed, for example ICAO codes with three characters and IATA codes such as `N/A`. The keywords return what Mimesis generates.

## Testing

- Every keyword is covered by at least one acceptance test.
- Acceptance tests exercise each keyword's parameters, including locales, enum values, ranges and invalid arguments.
- Acceptance suite passes consistently across repeated runs.

## Migration Guide

```robotframework
# Before
${vin}=      Fake VIN
${gpu}=      Fake Graphics Processor

# After
${code}=     Fake Vehicle Registration Code
${gpu}=      Fake GPU

# Person titles are unchanged
${title}=    Fake Title
# Text provider titles are now available as
${text_title}=    Fake Text Title
```
