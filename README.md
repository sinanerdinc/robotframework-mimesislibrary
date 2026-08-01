# robotframework-mimesislibrary

A [Robot Framework](https://robotframework.org/) keyword library that wraps the [Mimesis](https://mimesis.name/) fake data generator, providing over 100 keywords to generate synthetic data directly in your test suites.

## Installation

```bash
pip install robotframework-mimesislibrary
```

## Quick Start

```robotframework
*** Settings ***
Library    MimesisLibrary

*** Test Cases ***
Generate Person Data
    ${name}=      Fake Full Name
    ${email}=     Fake Email
    ${phone}=     Fake Phone Number
    Log Many      ${name}    ${email}    ${phone}

Use Per-Keyword Locale
    ${arabic_name}=    Fake First Name    locale=AR
    ${french_city}=    Fake City          locale=FR
    ${turkish_name}=   Fake Full Name     locale=TR
    Log Many           ${arabic_name}     ${french_city}    ${turkish_name}

Generate Internet Data
    ${ip}=     Fake IPv4
    ${url}=    Fake URL
    ${mac}=    Fake MAC Address
    Log Many   ${ip}    ${url}    ${mac}

Generate Unique ID
    ${uuid}=    Fake UUID
    ${token}=   Fake Token Hex
    Log Many    ${uuid}    ${token}
```

## Import Options

```robotframework
# Use default locale (English)
Library    MimesisLibrary

# Use a specific default locale
Library    MimesisLibrary    locale=TR

# Use with a fixed seed for reproducible data
Library    MimesisLibrary    locale=EN    seed=42
```

## Keyword Categories

| Category | Example Keywords |
|----------|-----------------|
| **Person** | `Fake First Name`, `Fake Full Name`, `Fake Email`, `Fake Password` |
| **Address** | `Fake City`, `Fake Country`, `Fake Street Name`, `Fake Zip Code` |
| **Internet** | `Fake IPv4`, `Fake URL`, `Fake MAC Address`, `Fake User Agent` |
| **Code** | `Fake EAN`, `Fake IMEI`, `Fake ISBN`, `Fake UUID` |
| **Cryptographic** | `Fake UUID`, `Fake Token Hex`, `Fake MD5`, `Fake SHA256` |
| **Datetime** | `Fake Date`, `Fake Time`, `Fake Datetime`, `Fake Timezone` |
| **Finance** | `Fake Bank Account`, `Fake Currency Code`, `Fake Cryptocurrency` |
| **Payment** | `Fake Credit Card Number`, `Fake CVV` |
| **Food** | `Fake Dish`, `Fake Drink`, `Fake Fruit`, `Fake Vegetable` |
| **Text** | `Fake Word`, `Fake Sentence`, `Fake Color`, `Fake Quote` |
| **Numeric** | `Fake Integer`, `Fake Float` |
| **Hardware** | `Fake CPU`, `Fake GPU`, `Fake RAM Size` |
| **Transport** | `Fake Car`, `Fake VIN`, `Fake Airplane` |
| **Development** | `Fake Programming Language`, `Fake OS`, `Fake License` |
| **Science** | `Fake Chemical Element`, `Fake Measure Unit` |
| **Path** | `Fake Root Path`, `Fake Project Dir` |

## Supported Locales

Mimesis supports 30+ locales. Locale-dependent keywords (Person, Address, Food, Text, Finance, Datetime) accept a `locale` parameter:

```robotframework
${name}=    Fake First Name    locale=TR    # Turkish
${name}=    Fake First Name    locale=AR    # Arabic
${name}=    Fake First Name    locale=JA    # Japanese
${name}=    Fake First Name    locale=DE    # German
${name}=    Fake First Name    locale=FR    # French
${name}=    Fake First Name    locale=RU    # Russian
```

Locale-independent keywords (`Fake UUID`, `Fake IPv4`, `Fake Integer`, etc.) ignore the `locale` parameter.

## Reproducible Data with Seeds

```robotframework
Library    MimesisLibrary    seed=42

*** Test Cases ***
Reproducible Test
    ${name}=    Fake First Name    # Always returns the same value
```

## Documentation

Full keyword documentation is available online:
👉 **[https://robotframework-mimesislibrary.sinanerdinc.com/](https://robotframework-mimesislibrary.sinanerdinc.com/)**

You can also generate the full keyword reference HTML locally:

```bash
python -m robot.libdoc MimesisLibrary docs/index.html
```

## Development Setup

```bash
git clone https://github.com/your-org/robotframework-mimesislibrary
cd robotframework-mimesislibrary
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -e ".[dev]"

# Run tests
make test

# Generate docs
make docs
```

## License

MIT License — see [LICENSE](LICENSE) for details.
