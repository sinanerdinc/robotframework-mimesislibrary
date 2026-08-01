*** Settings ***
Documentation     Acceptance test suite for MimesisLibrary.
...               Verifies that all keyword categories return non-empty,
...               correctly typed values and that per-keyword locale override works.
Library           MimesisLibrary    locale=EN
Library           Collections

*** Variables ***
${EXPECTED_UUID_LEN}     36
${EXPECTED_MD5_LEN}      32
${EXPECTED_SHA256_LEN}   64

*** Test Cases ***

# ---------------------------------------------------------------------------
# Library metadata
# ---------------------------------------------------------------------------

Library Version Is Returned
    [Documentation]    Verify the library version keyword returns a non-empty string.
    ${version}=    Get Mimesis Library Version
    Should Not Be Empty    ${version}

# ---------------------------------------------------------------------------
# Person
# ---------------------------------------------------------------------------

Fake First Name Returns Non-Empty String
    [Documentation]    Verify Fake First Name returns a non-empty string.
    ${name}=    Fake First Name
    Should Not Be Empty    ${name}

Fake First Name With Arabic Locale
    [Documentation]    Verify per-keyword locale override works for Arabic names.
    ${name}=    Fake First Name    locale=AR
    Should Not Be Empty    ${name}

Fake First Name With French Locale
    [Documentation]    Verify per-keyword locale override works for French names.
    ${name}=    Fake First Name    locale=FR
    Should Not Be Empty    ${name}

Fake Full Name Contains Space
    [Documentation]    Verify Fake Full Name returns a first + last name with a space.
    ${name}=    Fake Full Name
    Should Contain    ${name}    ${SPACE}

Fake Email Contains At Sign
    [Documentation]    Verify Fake Email returns a valid email format.
    ${email}=    Fake Email
    Should Contain    ${email}    @

Fake Password Has Correct Length
    [Documentation]    Verify Fake Password returns a string of the requested length.
    ${pw}=    Fake Password    length=24
    Length Should Be    ${pw}    24

Fake Age Is In Range
    [Documentation]    Verify Fake Age returns an integer within the specified bounds.
    ${age}=    Fake Age    minimum=18    maximum=65
    Should Be True    ${age} >= 18 and ${age} <= 65

# ---------------------------------------------------------------------------
# Address
# ---------------------------------------------------------------------------

Fake City Returns Non-Empty String
    [Documentation]    Verify Fake City returns a non-empty string.
    ${city}=    Fake City
    Should Not Be Empty    ${city}

Fake City With Turkish Locale
    [Documentation]    Verify per-keyword locale override for Turkish city names.
    ${city}=    Fake City    locale=TR
    Should Not Be Empty    ${city}

Fake Coordinates Contains Latitude And Longitude
    [Documentation]    Verify Fake Coordinates returns a dict with expected keys.
    ${coords}=    Fake Coordinates
    Dictionary Should Contain Key    ${coords}    latitude
    Dictionary Should Contain Key    ${coords}    longitude

Fake Zip Code Returns Non-Empty String
    [Documentation]    Verify Fake Zip Code returns a non-empty string.
    ${zip}=    Fake Zip Code
    Should Not Be Empty    ${zip}

# ---------------------------------------------------------------------------
# Internet
# ---------------------------------------------------------------------------

Fake IPv4 Has Correct Format
    [Documentation]    Verify Fake IPv4 returns a dot-separated 4-octet string.
    ${ip}=    Fake IPv4
    ${parts}=    Split String    ${ip}    .
    Length Should Be    ${parts}    4

Fake IPv6 Returns Non-Empty String
    [Documentation]    Verify Fake IPv6 returns a non-empty string.
    ${ip}=    Fake IPv6
    Should Not Be Empty    ${ip}

Fake URL Starts With HTTP
    [Documentation]    Verify Fake URL returns a URL starting with http.
    ${url}=    Fake URL
    Should Start With    ${url}    http

Fake MAC Address Has Six Octets
    [Documentation]    Verify Fake MAC Address has the correct colon-separated format.
    ${mac}=    Fake MAC Address
    ${parts}=    Split String    ${mac}    :
    Length Should Be    ${parts}    6

Fake HTTP Method Is Valid
    [Documentation]    Verify Fake HTTP Method returns a known HTTP verb.
    ${method}=    Fake HTTP Method
    Should Be True    '${method}' in ['GET','POST','PUT','DELETE','PATCH','HEAD','OPTIONS','CONNECT','TRACE']

# ---------------------------------------------------------------------------
# Code
# ---------------------------------------------------------------------------

Fake EAN13 Has 13 Digits
    [Documentation]    Verify Fake EAN returns a 13-digit string by default.
    ${ean}=    Fake EAN
    Length Should Be    ${ean}    13

Fake IMEI Has 15 Digits
    [Documentation]    Verify Fake IMEI returns a 15-digit numeric string.
    ${imei}=    Fake IMEI
    Length Should Be    ${imei}    15

Fake ISBN Returns Non-Empty String
    [Documentation]    Verify Fake ISBN returns a non-empty string.
    ${isbn}=    Fake ISBN
    Should Not Be Empty    ${isbn}

# ---------------------------------------------------------------------------
# Cryptographic
# ---------------------------------------------------------------------------

Fake UUID Has Correct Length
    [Documentation]    Verify Fake UUID returns a 36-character string.
    ${uuid}=    Fake UUID
    Length Should Be    ${uuid}    ${EXPECTED_UUID_LEN}

Fake MD5 Has Correct Length
    [Documentation]    Verify Fake MD5 returns a 32-character hex string.
    ${md5}=    Fake MD5
    Length Should Be    ${md5}    ${EXPECTED_MD5_LEN}

Fake SHA256 Has Correct Length
    [Documentation]    Verify Fake SHA256 returns a 64-character hex string.
    ${sha}=    Fake SHA256
    Length Should Be    ${sha}    ${EXPECTED_SHA256_LEN}

# ---------------------------------------------------------------------------
# Datetime
# ---------------------------------------------------------------------------

Fake Date Is ISO Format
    [Documentation]    Verify Fake Date returns a parseable ISO date string.
    ${date}=    Fake Date
    Should Match Regexp    ${date}    \\d{4}-\\d{2}-\\d{2}

Fake Timezone Contains Slash
    [Documentation]    Verify Fake Timezone returns an IANA timezone (contains a slash).
    ${tz}=    Fake Timezone
    Should Contain    ${tz}    /

Fake Month With German Locale
    [Documentation]    Verify per-keyword locale override for month names.
    ${month}=    Fake Month    locale=DE
    Should Not Be Empty    ${month}

# ---------------------------------------------------------------------------
# Finance
# ---------------------------------------------------------------------------

Fake Currency Code Is Three Characters
    [Documentation]    Verify Fake Currency Code returns a 3-character ISO code.
    ${code}=    Fake Currency Code
    Length Should Be    ${code}    3

Fake Cryptocurrency Symbol Returns Non-Empty String
    [Documentation]    Verify Fake Cryptocurrency Symbol returns a non-empty string.
    ${crypto}=    Fake Cryptocurrency Symbol
    Should Not Be Empty    ${crypto}

# ---------------------------------------------------------------------------
# Text
# ---------------------------------------------------------------------------

Fake Word Returns Non-Empty String
    [Documentation]    Verify Fake Word returns a non-empty string.
    ${word}=    Fake Word
    Should Not Be Empty    ${word}

Fake Sentence Ends With Punctuation
    [Documentation]    Verify Fake Sentence ends with valid punctuation (. ! ? " ').
    ${sentence}=    Fake Sentence
    Should Match Regexp    ${sentence}    [.!?"']$

Fake Hex Color Starts With Hash
    [Documentation]    Verify Fake Hex Color returns a '#RRGGBB' format string.
    ${color}=    Fake Hex Color
    Should Start With    ${color}    \#
    Length Should Be    ${color}    7

Fake Words Returns Correct Count
    [Documentation]    Verify Fake Words returns the requested number of words.
    ${words}=    Fake Words    quantity=7
    Length Should Be    ${words}    7

# ---------------------------------------------------------------------------
# Numeric
# ---------------------------------------------------------------------------

Fake Integer Is In Range
    [Documentation]    Verify Fake Integer returns a value within the given range.
    ${n}=    Fake Integer    start=100    end=200
    Should Be True    ${n} >= 100 and ${n} <= 200

Fake Float Is Between Zero And One
    [Documentation]    Verify Fake Float with default range returns a value in [0.0, 1.0].
    ${f}=    Fake Float
    Should Be True    ${f} >= 0.0 and ${f} <= 1.0

# ---------------------------------------------------------------------------
# Hardware
# ---------------------------------------------------------------------------

Fake CPU Returns Non-Empty String
    [Documentation]    Verify Fake CPU returns a non-empty string.
    ${cpu}=    Fake CPU
    Should Not Be Empty    ${cpu}

Fake RAM Size Returns Non-Empty String
    [Documentation]    Verify Fake RAM Size returns a non-empty string.
    ${ram}=    Fake RAM Size
    Should Not Be Empty    ${ram}

# ---------------------------------------------------------------------------
# Transport
# ---------------------------------------------------------------------------

Fake Car Returns Non-Empty String
    [Documentation]    Verify Fake Car returns a non-empty string.
    ${car}=    Fake Car
    Should Not Be Empty    ${car}

Fake Airplane Returns Non-Empty String
    [Documentation]    Verify Fake Airplane returns a non-empty string.
    ${plane}=    Fake Airplane
    Should Not Be Empty    ${plane}

# ---------------------------------------------------------------------------
# Development
# ---------------------------------------------------------------------------

Fake Programming Language Returns Non-Empty String
    [Documentation]    Verify Fake Programming Language returns a non-empty string.
    ${lang}=    Fake Programming Language
    Should Not Be Empty    ${lang}

Fake Boolean Is Bool
    [Documentation]    Verify Fake Boolean returns True or False.
    ${flag}=    Fake Boolean
    Should Be True    '${flag}' == 'True' or '${flag}' == 'False'

# ---------------------------------------------------------------------------
# Science
# ---------------------------------------------------------------------------

Fake Chemical Element Returns Non-Empty String
    [Documentation]    Verify Fake Chemical Element returns a non-empty string.
    ${element}=    Fake Chemical Element
    Should Not Be Empty    ${element}

Fake Measure Unit Returns Non-Empty String
    [Documentation]    Verify Fake Measure Unit returns a non-empty string.
    ${unit}=    Fake Measure Unit
    Should Not Be Empty    ${unit}

# ---------------------------------------------------------------------------
# Food
# ---------------------------------------------------------------------------

Fake Dish Returns Non-Empty String
    [Documentation]    Verify Fake Dish returns a non-empty string.
    ${dish}=    Fake Dish
    Should Not Be Empty    ${dish}

Fake Fruit With Turkish Locale
    [Documentation]    Verify per-keyword locale override for Turkish fruit names.
    ${fruit}=    Fake Fruit    locale=TR
    Should Not Be Empty    ${fruit}

# ---------------------------------------------------------------------------
# Payment
# ---------------------------------------------------------------------------

Fake CVV Has Correct Length
    [Documentation]    Verify Fake CVV returns a 3 or 4 digit string.
    ${cvv}=    Fake CVV
    ${len}=    Get Length    ${cvv}
    Should Be True    ${len} == 3 or ${len} == 4

Fake Bitcoin Address Returns Non-Empty String
    [Documentation]    Verify Fake Bitcoin Address returns a non-empty string.
    ${btc}=    Fake Bitcoin Address
    Should Not Be Empty    ${btc}

*** Keywords ***
Split String
    [Documentation]    Split a string by a separator and return a list.
    [Arguments]    ${string}    ${separator}
    ${parts}=    Evaluate    '${string}'.split('${separator}')
    RETURN    ${parts}
