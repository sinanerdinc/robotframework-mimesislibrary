*** Settings ***
Documentation     Acceptance test suite for MimesisLibrary.
...               Every public keyword is exercised with its default arguments and with
...               every argument it accepts (locale, gender, ranges, formats, enum values).
Library           MimesisLibrary    locale=EN
Library           Collections

*** Variables ***
${EXPECTED_UUID_LEN}     36
${EXPECTED_MD5_LEN}      32
${EXPECTED_SHA256_LEN}   64
@{LOCALES}               EN    TR    DE    FR    AR    JA    RU    ZH    az    ar-qa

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

Person Keywords Return Expected Types
    [Documentation]    Every Person keyword with default and non-default arguments.
    [Template]    Keyword Should Return Typed Value
    str     Fake First Name
    str     Fake First Name    locale=TR
    str     Fake First Name    gender=MALE
    str     Fake First Name    gender=FEMALE
    str     Fake First Name    locale=TR    gender=female
    str     Fake Last Name
    str     Fake Last Name     locale=FR
    str     Fake Last Name     gender=MALE
    str     Fake Last Name     locale=DE    gender=FEMALE
    str     Fake Full Name
    str     Fake Full Name     locale=AR
    str     Fake Full Name     gender=MALE
    str     Fake Full Name     locale=JA    gender=FEMALE
    str     Fake Title
    str     Fake Title         locale=TR
    str     Fake Title         gender=FEMALE
    str     Fake Title         locale=FR    gender=MALE
    str     Fake Email
    str     Fake Email         locale=TR
    str     Fake Username
    str     Fake Password
    str     Fake Password      length=8
    str     Fake Password      hashed=True
    str     Fake Password      length=24    hashed=True
    int     Fake Age
    int     Fake Age           minimum=20
    int     Fake Age           maximum=25
    int     Fake Age           minimum=30    maximum=31
    str     Fake Phone Number
    str     Fake Phone Number    locale=TR
    str     Fake Phone Number    e164=True
    str     Fake Phone Number    locale=TR    e164=True
    str     Fake Phone Number    e164=False
    str     Fake Gender
    str     Fake Gender        locale=TR
    str     Fake Height
    int     Fake Weight
    str     Fake Blood Type
    str     Fake Language
    str     Fake Language      locale=DE
    str     Fake Nationality
    str     Fake Nationality   locale=TR
    str     Fake Occupation
    str     Fake Occupation    locale=FR
    str     Fake Academic Degree
    str     Fake Academic Degree    locale=TR
    str     Fake University
    str     Fake University   locale=TR
    str     Fake Patronymic    locale=RU
    str     Fake Patronymic    locale=RU    gender=MALE
    str     Fake Patronymic    locale=UK    gender=FEMALE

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

Fake Email With Locale Contains At Sign
    [Documentation]    Verify Fake Email keeps a valid format with a locale override.
    ${email}=    Fake Email    locale=TR
    Should Contain    ${email}    @

Fake Password Has Correct Length
    [Documentation]    Verify Fake Password returns a string of the requested length.
    ${pw}=    Fake Password    length=24
    Length Should Be    ${pw}    24

Fake Password Hashed Is Hex Digest
    [Documentation]    Verify Fake Password with hashed=True returns a hex digest.
    ${pw}=    Fake Password    hashed=True
    Should Match Regexp    ${pw}    ^[0-9a-f]+$

Fake Age Is In Range
    [Documentation]    Verify Fake Age returns an integer within the specified bounds.
    ${age}=    Fake Age    minimum=18    maximum=65
    Should Be True    ${age} >= 18 and ${age} <= 65

Fake Age With Equal Bounds Returns That Value
    [Documentation]    Verify Fake Age honours both bounds.
    ${age}=    Fake Age    minimum=33    maximum=33
    Should Be Equal As Integers    ${age}    33

Fake Phone Number In E164 Format
    [Documentation]    Verify Fake Phone Number honours the e164 argument.
    ${phone}=    Fake Phone Number    locale=TR    e164=True
    Should Match Regexp    ${phone}    ^\\+\\d+$

Fake Phone Number In E164 Format For Every Call
    [Documentation]    Verify e164=True always yields a plain +digits number.
    FOR    ${index}    IN RANGE    20
        ${phone}=    Fake Phone Number    e164=True
        Should Match Regexp    ${phone}    ^\\+\\d+$
    END

Fake Patronymic With Russian Locale
    [Documentation]    Verify Fake Patronymic returns a value for locales that support it.
    ${patronymic}=    Fake Patronymic    locale=RU
    Should Not Be Empty    ${patronymic}

Fake Patronymic Follows Gender
    [Documentation]    Verify Fake Patronymic gender argument selects the matching suffix.
    ${male}=    Fake Patronymic    locale=RU    gender=MALE
    ${female}=    Fake Patronymic    locale=RU    gender=FEMALE
    Should Match Regexp    ${male}    (ич|ыч)$
    Should Match Regexp    ${female}    (на)$

Fake Patronymic Without Locale Support Returns None
    [Documentation]    Verify Fake Patronymic returns None for locales without patronymics.
    ${patronymic}=    Fake Patronymic    locale=EN
    Should Be Equal    ${patronymic}    ${None}

Fake Weight Is Positive Integer
    [Documentation]    Verify Fake Weight returns a positive integer.
    ${weight}=    Fake Weight
    Should Be True    ${weight} > 0

Person Keywords Reject Invalid Arguments
    [Documentation]    Invalid gender, locale and numeric arguments must raise an error.
    [Template]    Keyword Should Fail
    Fake First Name    gender=OTHER
    Fake Last Name     gender=OTHER
    Fake Full Name     gender=OTHER
    Fake Title         gender=OTHER
    Fake Patronymic    locale=RU    gender=OTHER
    Fake First Name    locale=ZZ
    Fake Password      length=abc
    Fake Age           minimum=abc

Person Parity Keywords Return Expected Types
    [Documentation]    Person keywords added from mimesis with their year range and mask arguments.
    [Template]    Keyword Should Return Typed Value
    str     Fake Birthdate
    str     Fake Birthdate      min_year=1990    max_year=2000
    int     Fake Gender Code
    str     Fake Gender Symbol
    str     Fake Identifier
    str     Fake Identifier     mask=###-#

Fake Birthdate Honours Year Range
    [Documentation]    Verify the birthdate year stays within min_year and max_year.
    ${fixed}=    Fake Birthdate    min_year=1990    max_year=1990
    Should Start With    ${fixed}    1990-
    FOR    ${index}    IN RANGE    20
        ${birthdate}=    Fake Birthdate    min_year=1990    max_year=2000
        ${year}=    Evaluate    int($birthdate[:4])
        Should Be True    1990 <= ${year} <= 2000
    END

Fake Gender Code Is Known Value
    [Documentation]    Verify Fake Gender Code returns one of the ISO/IEC 5218 codes.
    ${code}=    Fake Gender Code
    Should Be True    ${code} in [0, 1, 2, 9]

Fake Identifier Honours Mask
    [Documentation]    Verify each mask digit is replaced by a random digit.
    ${identifier}=    Fake Identifier    mask=###-#
    Should Match Regexp    ${identifier}    ^\\d{3}-\\d$

Fake Identifier Default Mask
    [Documentation]    Verify the default mask produces the ##-##/## shape.
    ${identifier}=    Fake Identifier
    Should Match Regexp    ${identifier}    ^\\d{2}-\\d{2}/\\d{2}$

Person Parity Keywords Reject Invalid Arguments
    [Documentation]    Non-numeric year arguments must raise an error.
    [Template]    Keyword Should Fail
    Fake Birthdate    min_year=abc

# ---------------------------------------------------------------------------
# Address
# ---------------------------------------------------------------------------

Address Keywords Return Expected Types
    [Documentation]    Every Address keyword with default and non-default arguments.
    [Template]    Keyword Should Return Typed Value
    str     Fake Address
    str     Fake Address            locale=TR
    str     Fake City
    str     Fake City               locale=TR
    str     Fake Country
    str     Fake Country            locale=TR
    str     Fake Country Code
    str     Fake Country Code       locale=TR
    str     Fake State
    str     Fake State              locale=TR
    str     Fake Street Name
    str     Fake Street Name        locale=TR
    str     Fake Street Number
    str     Fake Street Suffix
    str     Fake Street Suffix      locale=TR
    str     Fake Zip Code
    str     Fake Zip Code           locale=TR
    str     Fake Secondary Address
    str     Fake Secondary Address  locale=TR
    str     Fake Continent
    str     Fake Continent          locale=TR
    str     Fake Calling Code
    float   Fake Latitude
    float   Fake Longitude
    dict    Fake Coordinates

Fake City Returns Non-Empty String
    [Documentation]    Verify Fake City returns a non-empty string.
    ${city}=    Fake City
    Should Not Be Empty    ${city}

Fake City With Turkish Locale
    [Documentation]    Verify per-keyword locale override for Turkish city names.
    ${city}=    Fake City    locale=TR
    Should Not Be Empty    ${city}

Fake City With Azerbaijani Locale
    [Documentation]    Verify the locale added in newer mimesis versions can be selected.
    ${city}=    Fake City    locale=az
    Should Not Be Empty    ${city}

Fake Coordinates Contains Latitude And Longitude
    [Documentation]    Verify Fake Coordinates returns a dict with expected keys.
    ${coords}=    Fake Coordinates
    Dictionary Should Contain Key    ${coords}    latitude
    Dictionary Should Contain Key    ${coords}    longitude

Fake Latitude And Longitude Are In Range
    [Documentation]    Verify latitude and longitude stay within valid bounds.
    ${lat}=    Fake Latitude
    ${lon}=    Fake Longitude
    Should Be True    -90 <= ${lat} <= 90
    Should Be True    -180 <= ${lon} <= 180

Fake Country Code Has Two Letters
    [Documentation]    Verify Fake Country Code returns a two-letter code.
    ${code}=    Fake Country Code    locale=TR
    Length Should Be    ${code}    2

Fake Calling Code Starts With Plus
    [Documentation]    Verify Fake Calling Code returns an international prefix.
    ${code}=    Fake Calling Code
    Should Start With    ${code}    +

Fake Zip Code Returns Non-Empty String
    [Documentation]    Verify Fake Zip Code returns a non-empty string.
    ${zip}=    Fake Zip Code
    Should Not Be Empty    ${zip}

Address Parity Keywords Return Expected Types
    [Documentation]    Address keywords added from mimesis with their locale and default arguments.
    [Template]    Keyword Should Return Typed Value
    str     Fake Country Emoji Flag
    str     Fake Default Country
    str     Fake Default Country    locale=TR
    str     Fake IATA Code
    str     Fake ICAO Code
    str     Fake Postal Code
    str     Fake Postal Code        locale=JA
    str     Fake Federal Subject    locale=RU
    str     Fake Prefecture         locale=JA
    str     Fake Province           locale=TR
    str     Fake Region             locale=DE

Fake Default Country Follows Locale
    [Documentation]    Verify Fake Default Country returns the country name for the given locale.
    ${country}=    Fake Default Country    locale=TR
    Should Be Equal    ${country}    Türkiye

Fake IATA And ICAO Codes Have Expected Shape
    [Documentation]    Verify IATA codes have three characters and ICAO codes three or four.
    ...                The mimesis dataset contains digits, ``/`` (e.g. ``N/A``) and, for
    ...                roughly 0.1% of ICAO codes, only three characters, so the shape is
    ...                checked instead of letters only.
    FOR    ${index}    IN RANGE    50
        ${iata}=    Fake IATA Code
        ${icao}=    Fake ICAO Code
        Should Match Regexp    ${iata}    ^[A-Z0-9/]{3}$
        Should Match Regexp    ${icao}    ^[A-Z0-9]{3,4}$
    END

Fake Country Emoji Flag Is Not Ascii
    [Documentation]    Verify Fake Country Emoji Flag returns a non-ASCII emoji.
    ${flag}=    Fake Country Emoji Flag
    Should Be True    ord($flag[0]) > 127

Address Parity Keywords Reject Unknown Locale
    [Documentation]    An unknown locale must raise an error for every locale-aware address keyword.
    [Template]    Keyword Should Fail
    Fake Default Country    locale=ZZ
    Fake Postal Code        locale=ZZ
    Fake Federal Subject    locale=ZZ
    Fake Prefecture         locale=ZZ
    Fake Province           locale=ZZ
    Fake Region             locale=ZZ

# ---------------------------------------------------------------------------
# Internet
# ---------------------------------------------------------------------------

Internet Keywords Return Expected Types
    [Documentation]    Every Internet keyword with default and non-default arguments.
    [Template]    Keyword Should Return Typed Value
    str     Fake IPv4
    str     Fake IPv4 With Port
    str     Fake IPv4 CIDR
    str     Fake IPv6
    str     Fake IPv6 CIDR
    str     Fake Cloud Region
    str     Fake Cloud Region    separator=_
    str     Fake MAC Address
    str     Fake URL
    str     Fake URL             tld_type=GTLD
    str     Fake URL             tld_type=CCTLD
    str     Fake URL             tld_type=GEOTLD
    str     Fake URL             tld_type=UTLD
    str     Fake URL             tld_type=STLD
    str     Fake Domain Name
    str     Fake Domain Name     tld_type=GTLD
    str     Fake Domain Name     tld_type=CCTLD
    str     Fake Domain Name     tld_type=GEOTLD
    str     Fake Domain Name     tld_type=UTLD
    str     Fake Domain Name     tld_type=STLD
    str     Fake Hostname
    str     Fake Slug
    int     Fake Port
    int     Fake Port            port_range=ALL
    int     Fake Port            port_range=WELL_KNOWN
    int     Fake Port            port_range=EPHEMERAL
    int     Fake Port            port_range=REGISTERED
    str     Fake HTTP Method
    int     Fake HTTP Status Code
    str     Fake HTTP Status Message
    str     Fake User Agent
    str     Fake Emoji

Fake IPv4 Has Four Octets
    [Documentation]    Verify Fake IPv4 returns a dot-separated 4-octet string.
    ${ip}=    Fake IPv4
    ${parts}=    Split String    ${ip}    .
    Length Should Be    ${parts}    4

Fake IPv4 With Port Has Port
    [Documentation]    Verify Fake IPv4 With Port returns address:port.
    ${value}=    Fake IPv4 With Port
    Should Match Regexp    ${value}    ^\\d+\\.\\d+\\.\\d+\\.\\d+:\\d+$

Fake IPv6 Returns Non-Empty String
    [Documentation]    Verify Fake IPv6 returns a non-empty string.
    ${ip}=    Fake IPv6
    Should Not Be Empty    ${ip}

Fake IPv4 CIDR Contains Prefix Length
    [Documentation]    Verify Fake IPv4 CIDR returns an address with a prefix length.
    ${cidr}=    Fake IPv4 CIDR
    Should Match Regexp    ${cidr}    ^\\d+\\.\\d+\\.\\d+\\.\\d+/\\d+$

Fake IPv6 CIDR Contains Prefix Length
    [Documentation]    Verify Fake IPv6 CIDR returns an address with a prefix length.
    ${cidr}=    Fake IPv6 CIDR
    Should Match Regexp    ${cidr}    ^[0-9a-f:]+/\\d+$

Fake Cloud Region Uses Default Separator
    [Documentation]    Verify Fake Cloud Region uses a dash by default.
    ${region}=    Fake Cloud Region
    Should Contain    ${region}    -

Fake Cloud Region Uses Custom Separator
    [Documentation]    Verify Fake Cloud Region honours the separator argument.
    ${region}=    Fake Cloud Region    separator=_
    Should Contain    ${region}    _
    Should Not Contain    ${region}    -

Fake URL Starts With HTTP
    [Documentation]    Verify Fake URL returns a URL starting with http.
    ${url}=    Fake URL
    Should Start With    ${url}    http

Fake URL Honours TLD Type
    [Documentation]    Verify every tld_type value produces an http URL.
    FOR    ${tld}    IN    GTLD    CCTLD    GEOTLD    UTLD    STLD
        ${url}=    Fake URL    tld_type=${tld}
        Should Start With    ${url}    http
    END

Fake Domain Name Honours TLD Type
    [Documentation]    Verify the TLD of every domain belongs to the requested mimesis TLD category.
    FOR    ${tld_type}    IN    GTLD    CCTLD    GEOTLD    UTLD    STLD
        ${allowed}=    Evaluate    __import__('mimesis.datasets', fromlist=['TLD']).TLD['${tld_type}'.lower()]
        FOR    ${index}    IN RANGE    20
            ${domain}=    Fake Domain Name    tld_type=${tld_type}
            ${matches}=    Evaluate    any(map($domain.endswith, $allowed))
            Should Be True    ${matches}    ${domain} is not a ${tld_type} domain
        END
    END

Fake MAC Address Has Six Octets
    [Documentation]    Verify Fake MAC Address has the correct colon-separated format.
    ${mac}=    Fake MAC Address
    ${parts}=    Split String    ${mac}    :
    Length Should Be    ${parts}    6

Fake Port Is Within Valid Bounds
    [Documentation]    Verify the default port range stays within 0-65535.
    ${port}=    Fake Port
    Should Be True    0 <= ${port} <= 65535

Fake Port Honours Port Range
    [Documentation]    Verify each port_range value yields a port inside that range.
    FOR    ${index}    IN RANGE    20
        ${well_known}=    Fake Port    port_range=WELL_KNOWN
        Should Be True    0 <= ${well_known} <= 1023
        ${registered}=    Fake Port    port_range=REGISTERED
        Should Be True    1024 <= ${registered} <= 49151
        ${ephemeral}=    Fake Port    port_range=EPHEMERAL
        Should Be True    49152 <= ${ephemeral} <= 65535
    END

Fake HTTP Method Is Valid
    [Documentation]    Verify Fake HTTP Method returns a known HTTP verb.
    ${method}=    Fake HTTP Method
    Should Be True    '${method}' in ['GET','POST','PUT','DELETE','PATCH','HEAD','OPTIONS','CONNECT','TRACE']

Fake HTTP Status Code Is In Range
    [Documentation]    Verify Fake HTTP Status Code returns a valid status code.
    ${code}=    Fake HTTP Status Code
    Should Be True    100 <= ${code} <= 599

Fake Emoji Is Not Ascii
    [Documentation]    Verify Fake Emoji returns a non-ASCII character.
    ${emoji}=    Fake Emoji
    Should Be True    ord($emoji[0]) > 127

Internet Keywords Reject Invalid Arguments
    [Documentation]    Invalid enum values must raise an error.
    [Template]    Keyword Should Fail
    Fake URL            tld_type=NOPE
    Fake Domain Name    tld_type=NOPE
    Fake Port           port_range=NOPE

Internet Parity Keywords Return Expected Types
    [Documentation]    Internet keywords added from mimesis with their enum and optional arguments.
    [Template]    Keyword Should Return Typed Value
    str     Fake ASN
    str     Fake Content Type
    str     Fake Content Type       mime_type=IMAGE
    str     Fake Content Type       mime_type=TEXT
    str     Fake DSN
    str     Fake DSN                dsn_type=POSTGRES
    str     Fake DSN                dsn_type=REDIS
    str     Fake Public DNS
    dict    Fake HTTP Request Headers
    dict    Fake HTTP Response Headers
    dict    Fake Query Parameters
    dict    Fake Query Parameters   length=3
    str     Fake Query String
    str     Fake Query String       length=3
    str     Fake Special IPv4
    str     Fake Special IPv4       purpose=TEST_NET_1
    str     Fake Top Level Domain
    str     Fake Top Level Domain   tld_type=GTLD
    str     Fake URI
    str     Fake URI                scheme=HTTP    tld_type=CCTLD    subdomains=api,v1    query_params_count=1
    str     Fake URL Path
    str     Fake URL Path           parts_count=2

Fake ASN Has Expected Format
    [Documentation]    Verify Fake ASN is AS followed by digits.
    ${asn}=    Fake ASN
    Should Match Regexp    ${asn}    ^AS\\d+$

Fake Content Type Honours MIME Category
    [Documentation]    Verify each mime_type category yields a content type starting with that category.
    FOR    ${category}    IN    APPLICATION    AUDIO    IMAGE    MESSAGE    TEXT    VIDEO
        ${content_type}=    Fake Content Type    mime_type=${category}
        ${expected}=    Evaluate    $category.lower() + '/'
        Should Start With    ${content_type}    ${expected}
    END

Fake DSN Honours DSN Type
    [Documentation]    Verify each dsn_type yields a DSN whose scheme is the lower-case type name.
    FOR    ${dsn_type}    IN    POSTGRES    MYSQL    MONGODB    REDIS    COUCHBASE    MEMCACHED    RABBITMQ
        ${dsn}=    Fake DSN    dsn_type=${dsn_type}
        ${scheme}=    Evaluate    $dsn.split('://')[0]
        ${expected}=    Evaluate    $dsn_type.lower()
        Should Be Equal    ${scheme}    ${expected}
    END

Fake Public DNS Is IPv4 Address
    [Documentation]    Verify Fake Public DNS returns a dotted IPv4 address.
    ${dns}=    Fake Public DNS
    Should Match Regexp    ${dns}    ^\\d+\\.\\d+\\.\\d+\\.\\d+$

Fake Query Parameters Honours Length
    [Documentation]    Verify the length argument sets the number of query parameters.
    ${params}=    Fake Query Parameters    length=3
    ${count}=    Get Length    ${params}
    Should Be Equal As Integers    ${count}    3

Fake Query String Honours Length
    [Documentation]    Verify the length argument sets the number of query string pairs.
    ${query}=    Fake Query String    length=3
    ${pairs}=    Split String    ${query}    &
    Length Should Be    ${pairs}    3

Fake Special IPv4 Honours Purpose
    [Documentation]    Verify each documentation purpose yields an address in its reserved range.
    ${net1}=    Fake Special IPv4    purpose=TEST_NET_1
    Should Start With    ${net1}    192.0.2.
    ${net2}=    Fake Special IPv4    purpose=TEST_NET_2
    Should Start With    ${net2}    198.51.100.
    ${net3}=    Fake Special IPv4    purpose=TEST_NET_3
    Should Start With    ${net3}    203.0.113.

Fake Top Level Domain Honours TLD Type
    [Documentation]    Verify every returned TLD belongs to the requested mimesis TLD category.
    FOR    ${tld_type}    IN    GTLD    CCTLD    GEOTLD    UTLD    STLD
        ${allowed}=    Evaluate    __import__('mimesis.datasets', fromlist=['TLD']).TLD['${tld_type}'.lower()]
        FOR    ${index}    IN RANGE    20
            ${tld}=    Fake Top Level Domain    tld_type=${tld_type}
            Should Contain    ${allowed}    ${tld}    ${tld} is not a ${tld_type} TLD
        END
    END

Fake URI Default Scheme Is HTTPS
    [Documentation]    Verify Fake URI defaults to the https scheme.
    ${uri}=    Fake URI
    Should Start With    ${uri}    https://

Fake URI Honours Scheme
    [Documentation]    Verify the scheme argument is used as the URI prefix.
    ${uri}=    Fake URI    scheme=FTP
    Should Start With    ${uri}    ftp://

Fake URI Honours Subdomains
    [Documentation]    Verify the host starts with one of the comma-separated subdomains.
    FOR    ${index}    IN RANGE    20
        ${uri}=    Fake URI    subdomains=api,v1
        Should Match Regexp    ${uri}    ^https://(api|v1)\\.
    END

Fake URI Honours Query Params Count
    [Documentation]    Verify query_params_count sets the number of query parameters.
    ${uri}=    Fake URI    query_params_count=2
    ${count}=    Evaluate    $uri.count('=')
    Should Be Equal As Integers    ${count}    2

Fake URI Rejects Unknown Scheme
    [Documentation]    An unknown URL scheme must raise an error.
    Keyword Should Fail    Fake URI    scheme=NOPE

Fake URL Path Honours Segments
    [Documentation]    Verify parts_count sets the number of path segments.
    ${path}=    Fake URL Path    parts_count=3
    ${segments}=    Evaluate    len($path.split('/'))
    Should Be Equal As Integers    ${segments}    3

Internet Parity Keywords Reject Invalid Arguments
    [Documentation]    Unknown enum values must raise an error.
    [Template]    Keyword Should Fail
    Fake Content Type         mime_type=NOPE
    Fake DSN                  dsn_type=NOPE
    Fake Special IPv4         purpose=NOPE
    Fake Top Level Domain     tld_type=NOPE

# ---------------------------------------------------------------------------
# Code
# ---------------------------------------------------------------------------

Code Keywords Return Expected Types
    [Documentation]    Every Code keyword with default and non-default arguments.
    [Template]    Keyword Should Return Typed Value
    str     Fake EAN
    str     Fake EAN           fmt=EAN13
    str     Fake EAN           fmt=EAN8
    str     Fake EAN           fmt=ean8
    str     Fake IMEI
    str     Fake ISBN
    str     Fake ISBN          fmt=ISBN13
    str     Fake ISBN          fmt=ISBN10
    str     Fake ISBN          fmt=isbn10
    str     Fake ISSN
    str     Fake PIN
    str     Fake PIN           mask=######
    str     Fake Locale Code

Fake EAN13 Has Thirteen Digits
    [Documentation]    Verify Fake EAN returns 13 digits by default.
    ${ean}=    Fake EAN
    Should Match Regexp    ${ean}    ^\\d{13}$

Fake EAN8 Has Eight Digits
    [Documentation]    Verify Fake EAN with fmt=EAN8 returns 8 digits.
    ${ean}=    Fake EAN    fmt=EAN8
    Should Match Regexp    ${ean}    ^\\d{8}$

Fake IMEI Has Fifteen Digits
    [Documentation]    Verify Fake IMEI returns a 15-digit string.
    ${imei}=    Fake IMEI
    Should Match Regexp    ${imei}    ^\\d{15}$

Fake ISBN13 Has Thirteen Digits
    [Documentation]    Verify Fake ISBN returns 13 digits (ignoring hyphens) by default.
    ${isbn}=    Fake ISBN
    ${digits}=    Remove Hyphens    ${isbn}
    Length Should Be    ${digits}    13

Fake ISBN10 Has Ten Characters
    [Documentation]    Verify Fake ISBN with fmt=ISBN10 returns 10 characters (ignoring hyphens).
    ${isbn}=    Fake ISBN    fmt=ISBN10
    ${digits}=    Remove Hyphens    ${isbn}
    Length Should Be    ${digits}    10

Fake PIN Has Four Digits By Default
    [Documentation]    Verify Fake PIN returns a 4-digit PIN by default.
    ${pin}=    Fake PIN
    Should Match Regexp    ${pin}    ^\\d{4}$

Fake PIN Honours Mask
    [Documentation]    Verify Fake PIN follows the supplied mask.
    ${pin}=    Fake PIN    mask=######
    Should Match Regexp    ${pin}    ^\\d{6}$

Fake ISSN Has Expected Format
    [Documentation]    Verify Fake ISSN looks like NNNN-NNNN.
    ${issn}=    Fake ISSN
    Should Match Regexp    ${issn}    ^\\d{4}-\\d{3}[\\dX]$

Code Keywords Reject Invalid Arguments
    [Documentation]    Invalid enum values must raise an error.
    [Template]    Keyword Should Fail
    Fake EAN     fmt=EAN99
    Fake ISBN    fmt=ISBN99

# ---------------------------------------------------------------------------
# Cryptographic
# ---------------------------------------------------------------------------

Cryptographic Keywords Return Expected Types
    [Documentation]    Every Cryptographic keyword with default and non-default arguments.
    [Template]    Keyword Should Return Typed Value
    str     Fake UUID
    str     Fake JWT
    str     Fake JWT                    algorithm=HS384
    str     Fake API Key
    str     Fake API Key                prefix=sk_
    str     Fake API Key                length=16
    str     Fake API Key                fmt=base64
    str     Fake API Key                prefix=sk_    length=16    fmt=base64
    str     Fake Certificate Fingerprint
    str     Fake Certificate Fingerprint    algorithm=sha1
    str     Fake Certificate Fingerprint    algorithm=sha256
    str     Fake Hash
    str     Fake Hash                   algorithm=SHA3_256
    str     Fake MD5
    str     Fake SHA1
    str     Fake SHA256
    str     Fake SHA512
    str     Fake Token Hex
    str     Fake Token Hex              entropy=16
    str     Fake Token URL Safe
    str     Fake Token URL Safe         entropy=16
    bytes   Fake Token Bytes
    bytes   Fake Token Bytes            entropy=16

Fake UUID Has Correct Length
    [Documentation]    Verify Fake UUID returns a 36-character string.
    ${uuid}=    Fake UUID
    Length Should Be    ${uuid}    ${EXPECTED_UUID_LEN}

Fake JWT Has Three Parts
    [Documentation]    Verify Fake JWT returns header.payload.signature.
    ${jwt}=    Fake JWT
    ${parts}=    Split String    ${jwt}    .
    Length Should Be    ${parts}    3

Fake JWT Honours Algorithm
    [Documentation]    Verify the algorithm argument ends up in the JWT header.
    FOR    ${algorithm}    IN    HS256    HS384    HS512
        ${jwt}=    Fake JWT    algorithm=${algorithm}
        ${header}=    Evaluate    __import__('json').loads(__import__('base64').urlsafe_b64decode($jwt.split('.')[0] + '=='))
        Should Be Equal    ${header}[alg]    ${algorithm}
    END

Fake JWT Honours Payload
    [Documentation]    Verify the payload argument is encoded into the JWT.
    ${payload}=    Create Dictionary    sub=robot    role=tester
    ${jwt}=    Fake JWT    payload=${payload}
    ${claims}=    Evaluate    __import__('json').loads(__import__('base64').urlsafe_b64decode($jwt.split('.')[1] + '=='))
    Should Be Equal    ${claims}[sub]    robot
    Should Be Equal    ${claims}[role]    tester

Fake API Key Honours Prefix And Length
    [Documentation]    Verify Fake API Key starts with the given prefix and has the given length.
    ${key}=    Fake API Key    prefix=sk_    length=16
    Should Start With    ${key}    sk_
    Length Should Be    ${key}    19

Fake API Key Defaults
    [Documentation]    Verify Fake API Key defaults to 32 hex characters without prefix.
    ${key}=    Fake API Key
    Should Match Regexp    ${key}    ^[0-9a-f]{32}$

Fake API Key Honours Format
    [Documentation]    Verify fmt=hex and fmt=base64 yield the requested length.
    ${hex}=    Fake API Key    length=20    fmt=hex
    Length Should Be    ${hex}    20
    Should Match Regexp    ${hex}    ^[0-9a-f]+$
    ${b64}=    Fake API Key    length=20    fmt=base64
    Length Should Be    ${b64}    20

Fake Certificate Fingerprint Honours Algorithm
    [Documentation]    Verify sha1 gives 20 octets and sha256 gives 32 octets.
    ${sha1}=    Fake Certificate Fingerprint    algorithm=sha1
    ${parts}=    Split String    ${sha1}    :
    Length Should Be    ${parts}    20
    ${sha256}=    Fake Certificate Fingerprint    algorithm=sha256
    ${parts}=    Split String    ${sha256}    :
    Length Should Be    ${parts}    32

Fake Hash Has Expected Length For Every Algorithm
    [Documentation]    Verify Fake Hash supports every mimesis hash algorithm.
    [Template]    Fake Hash Should Have Length
    MD5         32
    SHA1        40
    SHA224      56
    SHA256      64
    SHA384      96
    SHA512      128
    BLAKE2B     128
    BLAKE2S     64
    SHA3_224    56
    SHA3_256    64
    SHA3_384    96
    SHA3_512    128
    SHAKE128    64
    SHAKE256    64
    sha3_256    64

Fake Hash Defaults To SHA256
    [Documentation]    Verify Fake Hash without arguments returns a SHA-256 digest.
    ${hash}=    Fake Hash
    Length Should Be    ${hash}    ${EXPECTED_SHA256_LEN}

Fake MD5 Has Correct Length
    [Documentation]    Verify Fake MD5 returns a 32-character hex string.
    ${md5}=    Fake MD5
    Length Should Be    ${md5}    ${EXPECTED_MD5_LEN}

Fake SHA1 Has Correct Length
    [Documentation]    Verify Fake SHA1 returns a 40-character hex string.
    ${sha}=    Fake SHA1
    Length Should Be    ${sha}    40

Fake SHA256 Has Correct Length
    [Documentation]    Verify Fake SHA256 returns a 64-character hex string.
    ${sha}=    Fake SHA256
    Length Should Be    ${sha}    ${EXPECTED_SHA256_LEN}

Fake SHA512 Has Correct Length
    [Documentation]    Verify Fake SHA512 returns a 128-character hex string.
    ${sha}=    Fake SHA512
    Length Should Be    ${sha}    128

Fake Token Hex Honours Entropy
    [Documentation]    Verify Fake Token Hex length is twice the entropy.
    ${default}=    Fake Token Hex
    Length Should Be    ${default}    64
    ${short}=    Fake Token Hex    entropy=16
    Length Should Be    ${short}    32

Fake Token URL Safe Honours Entropy
    [Documentation]    Verify a larger entropy yields a longer URL-safe token.
    ${short}=    Fake Token URL Safe    entropy=8
    ${long}=    Fake Token URL Safe    entropy=64
    Should Match Regexp    ${short}    ^[A-Za-z0-9_-]+$
    ${short_len}=    Get Length    ${short}
    ${long_len}=    Get Length    ${long}
    Should Be True    ${long_len} > ${short_len}

Fake Token Bytes Honours Entropy
    [Documentation]    Verify Fake Token Bytes returns exactly entropy bytes.
    ${default}=    Fake Token Bytes
    Length Should Be    ${default}    32
    ${short}=    Fake Token Bytes    entropy=16
    Length Should Be    ${short}    16

Cryptographic Keywords Reject Invalid Arguments
    [Documentation]    Invalid algorithm and format values must raise an error.
    [Template]    Keyword Should Fail
    Fake Hash                       algorithm=NOPE
    Fake API Key                    fmt=NOPE
    Fake Certificate Fingerprint    algorithm=NOPE
    Fake Token Hex                  entropy=abc

Fake Mnemonic Phrase Has Words
    [Documentation]    Verify Fake Mnemonic Phrase returns a multi-word phrase.
    ${phrase}=    Fake Mnemonic Phrase
    ${words}=    Evaluate    len($phrase.split())
    Should Be True    ${words} >= 12

# ---------------------------------------------------------------------------
# Datetime
# ---------------------------------------------------------------------------

Datetime Keywords Return Expected Types
    [Documentation]    Every Datetime keyword with default and non-default arguments.
    [Template]    Keyword Should Return Typed Value
    str     Fake Date
    str     Fake Date               start=2000    end=2024
    str     Fake Time
    str     Fake Datetime
    str     Fake Datetime           start=2020    end=2024
    str     Fake Timezone
    str     Fake Month
    str     Fake Month              locale=TR
    str     Fake Day Of Week
    str     Fake Day Of Week        locale=TR
    int     Fake Year
    int     Fake Year               minimum=2000
    int     Fake Year               maximum=2020
    int     Fake Year               minimum=2000    maximum=2020
    str     Fake Periodicity
    str     Fake Periodicity        locale=TR
    str     Fake Past Date
    str     Fake Past Date          days=7
    str     Fake Future Date
    str     Fake Future Date        days=7
    str     Fake Past Datetime
    str     Fake Past Datetime      days=7
    str     Fake Past Datetime      timezone=Europe/Istanbul
    str     Fake Past Datetime      days=7    timezone=UTC
    str     Fake Future Datetime
    str     Fake Future Datetime    days=7
    str     Fake Future Datetime    timezone=Europe/Istanbul
    str     Fake Future Datetime    days=7    timezone=UTC

Fake Date Is ISO Format
    [Documentation]    Verify Fake Date returns a parseable ISO date string.
    ${date}=    Fake Date
    Should Match Regexp    ${date}    \\d{4}-\\d{2}-\\d{2}

Fake Date Honours Year Range
    [Documentation]    Verify Fake Date stays within start and end years.
    FOR    ${index}    IN RANGE    20
        ${date}=    Fake Date    start=2000    end=2001
        ${year}=    Evaluate    int($date[:4])
        Should Be True    2000 <= ${year} <= 2001
    END

Fake Time Is ISO Format
    [Documentation]    Verify Fake Time returns HH:MM:SS.
    ${time}=    Fake Time
    Should Match Regexp    ${time}    ^\\d{2}:\\d{2}:\\d{2}

Fake Datetime Is ISO Format
    [Documentation]    Verify Fake Datetime returns a parseable ISO datetime string.
    ${dt}=    Fake Datetime
    Should Match Regexp    ${dt}    ^\\d{4}-\\d{2}-\\d{2}T\\d{2}:\\d{2}:\\d{2}

Fake Datetime Honours Year Range
    [Documentation]    Verify Fake Datetime stays within start and end years.
    FOR    ${index}    IN RANGE    20
        ${dt}=    Fake Datetime    start=2020    end=2021
        ${year}=    Evaluate    int($dt[:4])
        Should Be True    2020 <= ${year} <= 2021
    END

Fake Year Honours Bounds
    [Documentation]    Verify Fake Year honours minimum and maximum.
    ${year}=    Fake Year    minimum=2000    maximum=2020
    Should Be True    2000 <= ${year} <= 2020

Fake Past Date Is In The Past Window
    [Documentation]    Verify Fake Past Date lies between (today - days) and today.
    ${date}=    Fake Past Date    days=10
    ${delta}=    Evaluate    (__import__('datetime').date.today() - __import__('datetime').date.fromisoformat($date)).days
    Should Be True    0 <= ${delta} <= 10

Fake Future Date Is In The Future Window
    [Documentation]    Verify Fake Future Date lies between today and (today + days).
    ${date}=    Fake Future Date    days=10
    ${delta}=    Evaluate    (__import__('datetime').date.fromisoformat($date) - __import__('datetime').date.today()).days
    Should Be True    0 <= ${delta} <= 10

Fake Past Datetime Is Before Now
    [Documentation]    Verify Fake Past Datetime is not in the future.
    ${dt}=    Fake Past Datetime    days=10
    ${is_past}=    Evaluate    __import__('datetime').datetime.fromisoformat($dt) <= __import__('datetime').datetime.now()
    Should Be True    ${is_past}

Fake Future Datetime Is After Now
    [Documentation]    Verify Fake Future Datetime is not in the past.
    ${dt}=    Fake Future Datetime    days=10
    ${is_future}=    Evaluate    __import__('datetime').datetime.fromisoformat($dt) >= __import__('datetime').datetime.now()
    Should Be True    ${is_future}

Fake Datetime With Timezone Contains Offset
    [Documentation]    Verify the timezone argument produces a timezone-aware datetime.
    ${past}=    Fake Past Datetime    timezone=Europe/Istanbul
    Should Match Regexp    ${past}    \\+03:00$
    ${future}=    Fake Future Datetime    timezone=Europe/Istanbul
    Should Match Regexp    ${future}    \\+03:00$

Fake Timezone Contains Slash
    [Documentation]    Verify Fake Timezone returns an IANA timezone (contains a slash).
    ${tz}=    Fake Timezone
    Should Contain    ${tz}    /

Fake Month With German Locale
    [Documentation]    Verify per-keyword locale override for month names.
    ${month}=    Fake Month    locale=DE
    Should Not Be Empty    ${month}

Datetime Keywords Reject Invalid Arguments
    [Documentation]    Invalid numeric and locale arguments must raise an error.
    [Template]    Keyword Should Fail
    Fake Date              start=abc
    Fake Year              minimum=abc
    Fake Past Date         days=abc
    Fake Future Datetime   timezone=Not/AZone
    Fake Month             locale=ZZ

Datetime Parity Keywords Return Expected Types
    [Documentation]    Datetime keywords added from mimesis with their format and range arguments.
    [Template]    Keyword Should Return Typed Value
    int     Fake Day Of Month
    str     Fake GMT Offset
    float   Fake Duration
    float   Fake Duration    min_duration=1    max_duration=5    duration_unit=HOURS
    float   Fake Duration    duration_unit=SECONDS
    str     Fake Formatted Date
    str     Fake Formatted Date         fmt=%d/%m/%Y
    str     Fake Formatted Date         locale=DE
    str     Fake Formatted Datetime
    str     Fake Formatted Datetime     fmt=%Y-%m-%d %H:%M    locale=JA
    str     Fake Formatted Time
    str     Fake Formatted Time         fmt=%H:%M
    int     Fake Timestamp
    str     Fake Timestamp              fmt=ISO_8601
    str     Fake Timestamp              fmt=RFC_3339
    str     Fake Week Date
    str     Fake Week Date              start=2020    end=2024

Fake Day Of Month Is In Range
    [Documentation]    Verify Fake Day Of Month returns a day between 1 and 31.
    ${day}=    Fake Day Of Month
    Should Be True    1 <= ${day} <= 31

Fake GMT Offset Starts With UTC
    [Documentation]    Verify Fake GMT Offset returns a UTC offset string.
    ${offset}=    Fake GMT Offset
    Should Start With    ${offset}    UTC

Fake Duration Honours Unit And Range
    [Documentation]    Verify duration is returned in seconds for the requested unit and range.
    ${hours}=    Fake Duration    min_duration=2    max_duration=2    duration_unit=HOURS
    Should Be Equal As Numbers    ${hours}    7200
    ${millis}=    Fake Duration    min_duration=500    max_duration=500    duration_unit=MILLISECONDS
    Should Be Equal As Numbers    ${millis}    0.5
    FOR    ${index}    IN RANGE    20
        ${default}=    Fake Duration
        Should Be True    60 <= ${default} <= 600
    END

Fake Formatted Date Honours Format And Year
    [Documentation]    Verify fmt and the start and end years are applied to the formatted date.
    ${date}=    Fake Formatted Date    fmt=%d/%m/%Y    start=2000    end=2000
    Should Match Regexp    ${date}    ^\\d{2}/\\d{2}/2000$

Fake Formatted Date Default Uses Locale Format
    [Documentation]    Verify the default format follows the requested locale (German uses dd.mm.yyyy).
    ${date}=    Fake Formatted Date    locale=DE
    Should Match Regexp    ${date}    ^\\d{2}\\.\\d{2}\\.\\d{4}$

Fake Formatted Datetime Honours Format And Year
    [Documentation]    Verify fmt and the start and end years are applied to the formatted datetime.
    ${dt}=    Fake Formatted Datetime    fmt=%Y-%m-%d %H:%M    start=2020    end=2020
    Should Match Regexp    ${dt}    ^2020-\\d{2}-\\d{2} \\d{2}:\\d{2}$

Fake Formatted Time Honours Format
    [Documentation]    Verify fmt is applied to the formatted time.
    ${time}=    Fake Formatted Time    fmt=%H:%M
    Should Match Regexp    ${time}    ^\\d{2}:\\d{2}$

Fake Timestamp Honours Format
    [Documentation]    Verify each timestamp format produces its documented shape.
    ${posix}=    Fake Timestamp
    Should Be True    isinstance(${posix}, int)
    ${iso}=    Fake Timestamp    fmt=ISO_8601
    Should Contain    ${iso}    T
    ${rfc}=    Fake Timestamp    fmt=RFC_3339
    Should End With    ${rfc}    Z

Fake Week Date Honours Year Range
    [Documentation]    Verify Fake Week Date returns a week within the requested year.
    ${week}=    Fake Week Date    start=2020    end=2020
    Should Match Regexp    ${week}    ^2020-W\\d{1,2}$

Datetime Parity Keywords Reject Invalid Arguments
    [Documentation]    Unknown timestamp format, duration unit and locale must raise an error.
    [Template]    Keyword Should Fail
    Fake Timestamp           fmt=NOPE
    Fake Duration            duration_unit=NOPE
    Fake Formatted Date      locale=ZZ
    Fake Formatted Datetime  locale=ZZ

# ---------------------------------------------------------------------------
# Finance
# ---------------------------------------------------------------------------

Finance Keywords Return Expected Types
    [Documentation]    Every Finance keyword with default and non-default arguments.
    [Template]    Keyword Should Return Typed Value
    str       Fake Bank Account
    str       Fake Bank Account         locale=TR
    str       Fake Currency Code
    str       Fake Currency Code        locale=TR
    str       Fake Currency Symbol
    str       Fake Currency Symbol      locale=TR
    str       Fake Stock Name
    str       Fake Stock Name           locale=TR
    str       Fake Stock Ticker
    str       Fake Stock Ticker         locale=TR
    str       Fake Cryptocurrency Symbol
    float     Fake Price
    float     Fake Price                minimum=1.0
    float     Fake Price                maximum=500.0
    float     Fake Price                minimum=1.0    maximum=2.0
    float     Fake Price                precision=4
    Decimal   Fake Price                as_decimal=True
    float     Fake Price                as_decimal=False
    Decimal   Fake Price                minimum=1.0    maximum=2.0    precision=3    as_decimal=True

Fake Currency Code Is Three Characters
    [Documentation]    Verify Fake Currency Code returns a 3-character ISO code.
    ${code}=    Fake Currency Code
    Length Should Be    ${code}    3

Fake Currency Code With Turkish Locale
    [Documentation]    Verify the locale argument is accepted for currency codes.
    ${code}=    Fake Currency Code    locale=TR
    Length Should Be    ${code}    3

Fake Cryptocurrency Symbol Returns Non-Empty String
    [Documentation]    Verify Fake Cryptocurrency Symbol returns a non-empty string.
    ${crypto}=    Fake Cryptocurrency Symbol
    Should Not Be Empty    ${crypto}

Fake Price Honours Range
    [Documentation]    Verify Fake Price stays within minimum and maximum.
    FOR    ${index}    IN RANGE    20
        ${price}=    Fake Price    minimum=10    maximum=20
        Should Be True    10 <= ${price} <= 20
    END

Fake Price Honours Precision
    [Documentation]    Verify Fake Price rounds to the requested number of decimals.
    ${price}=    Fake Price    minimum=1    maximum=1000    precision=1
    ${decimals}=    Evaluate    len(str($price).split('.')[-1])
    Should Be True    ${decimals} <= 1

Fake Price As Decimal Returns Decimal
    [Documentation]    Verify Fake Price accepts the as_decimal argument from Robot Framework.
    ${price}=    Fake Price    minimum=10    maximum=20    precision=3    as_decimal=True
    ${type}=    Evaluate    type($price).__name__
    Should Be Equal    ${type}    Decimal
    Should Be True    10 <= ${price} <= 20

Finance Parity Keywords Return Expected Types
    [Documentation]    Finance keywords added from mimesis with their locale and precision arguments.
    [Template]    Keyword Should Return Typed Value
    str       Fake Company
    str       Fake Company            locale=DE
    str       Fake Company Type
    str       Fake Company Type       abbr=True
    str       Fake Company Type       locale=FR    abbr=True
    str       Fake Stock Exchange
    str       Fake Stock Exchange     locale=JA
    str       Fake Cryptocurrency ISO Code
    float     Fake Price In BTC
    float     Fake Price In BTC       minimum=0.5    maximum=1.0    precision=3
    Decimal   Fake Price In BTC       as_decimal=True

Fake Cryptocurrency ISO Code Is Uppercase
    [Documentation]    Verify Fake Cryptocurrency ISO Code returns an uppercase code.
    ${code}=    Fake Cryptocurrency ISO Code
    Should Match Regexp    ${code}    ^[A-Z]+$

Fake Price In BTC Honours Range And Precision
    [Documentation]    Verify Fake Price In BTC stays in range and respects precision.
    ${fixed}=    Fake Price In BTC    minimum=0.5    maximum=0.5    precision=4
    Should Be Equal As Numbers    ${fixed}    0.5
    FOR    ${index}    IN RANGE    20
        ${price}=    Fake Price In BTC    precision=4
        Should Be True    0 <= ${price} <= 2
        ${decimals}=    Evaluate    len(str($price).split('.')[-1])
        Should Be True    ${decimals} <= 4
    END

Fake Company Follows Locale
    [Documentation]    Verify the locale argument is accepted for company names.
    ${company}=    Fake Company    locale=DE
    Should Not Be Empty    ${company}

Finance Parity Keywords Reject Unknown Locale
    [Documentation]    An unknown locale must raise an error for locale-aware finance keywords.
    [Template]    Keyword Should Fail
    Fake Company            locale=ZZ
    Fake Company Type       locale=ZZ
    Fake Stock Exchange     locale=ZZ

# ---------------------------------------------------------------------------
# Payment
# ---------------------------------------------------------------------------

Payment Keywords Return Expected Types
    [Documentation]    Every Payment keyword with default and non-default arguments.
    [Template]    Keyword Should Return Typed Value
    str     Fake Credit Card Number
    str     Fake Credit Card Number    card_type=VISA
    str     Fake Credit Card Number    card_type=MASTER_CARD
    str     Fake Credit Card Number    card_type=AMERICAN_EXPRESS
    str     Fake Credit Card Number    card_type=visa
    str     Fake Credit Card Expiration Date
    str     Fake Credit Card Expiration Date    minimum=2030
    str     Fake Credit Card Expiration Date    maximum=2035
    str     Fake Credit Card Expiration Date    minimum=2028    maximum=2030
    str     Fake CVV
    str     Fake Credit Card Network
    str     Fake Bitcoin Address
    str     Fake Ethereum Address

Fake Credit Card Number Honours Card Type
    [Documentation]    Verify card numbers have the expected prefix per network.
    ${visa}=    Fake Credit Card Number    card_type=VISA
    Should Start With    ${visa}    4
    ${master}=    Fake Credit Card Number    card_type=MASTER_CARD
    Should Match Regexp    ${master}    ^(5[1-5]|2[2-7])
    ${amex}=    Fake Credit Card Number    card_type=AMERICAN_EXPRESS
    Should Match Regexp    ${amex}    ^3[47]

Fake Credit Card Expiration Date Honours Years
    [Documentation]    Verify the expiration year stays within minimum and maximum.
    FOR    ${index}    IN RANGE    20
        ${exp}=    Fake Credit Card Expiration Date    minimum=2030    maximum=2031
        Should Match Regexp    ${exp}    ^\\d{2}/(2030|2031)$
    END

Fake CVV Has Three Digits
    [Documentation]    Verify Fake CVV returns a 3-digit string.
    ${cvv}=    Fake CVV
    Should Match Regexp    ${cvv}    ^\\d{3}$

Fake Bitcoin Address Has Expected Prefix
    [Documentation]    Verify Fake Bitcoin Address starts with 1 or 3 and is 26-35 characters long.
    ${address}=    Fake Bitcoin Address
    Should Match Regexp    ${address}    ^[13][a-zA-Z0-9]{25,34}$

Fake Ethereum Address Has Expected Format
    [Documentation]    Verify Fake Ethereum Address looks like 0x followed by 40 hex characters.
    ${address}=    Fake Ethereum Address
    Should Match Regexp    ${address}    ^0x[0-9a-fA-F]{40}$

Payment Keywords Reject Invalid Arguments
    [Documentation]    Unknown card types must raise an error.
    [Template]    Keyword Should Fail
    Fake Credit Card Number    card_type=NOPE

Payment Parity Keywords Return Expected Types
    [Documentation]    Payment keywords added from mimesis with their gender argument.
    [Template]    Keyword Should Return Typed Value
    str     Fake CID
    dict    Fake Credit Card Owner
    dict    Fake Credit Card Owner    gender=MALE
    dict    Fake Credit Card Owner    gender=FEMALE

Fake CID Is Numeric
    [Documentation]    Verify Fake CID returns a numeric string.
    ${cid}=    Fake CID
    Should Match Regexp    ${cid}    ^\\d+$

Fake Credit Card Owner Has Card Details
    [Documentation]    Verify the owner dictionary contains card number, expiry and owner name.
    ${owner}=    Fake Credit Card Owner    gender=FEMALE
    Dictionary Should Contain Key    ${owner}    credit_card
    Dictionary Should Contain Key    ${owner}    expiration_date
    Dictionary Should Contain Key    ${owner}    owner

Payment Parity Keywords Reject Invalid Gender
    [Documentation]    An unknown gender must raise an error.
    Keyword Should Fail    Fake Credit Card Owner    gender=OTHER

# ---------------------------------------------------------------------------
# Food
# ---------------------------------------------------------------------------

Food Keywords Return Expected Types
    [Documentation]    Every Food keyword with default and non-default arguments.
    [Template]    Keyword Should Return Typed Value
    str     Fake Dish
    str     Fake Dish         locale=TR
    str     Fake Drink
    str     Fake Drink        locale=TR
    str     Fake Fruit
    str     Fake Fruit        locale=TR
    str     Fake Spice
    str     Fake Spice        locale=TR
    str     Fake Vegetable
    str     Fake Vegetable    locale=TR

Fake Dish Returns Non-Empty String
    [Documentation]    Verify Fake Dish returns a non-empty string.
    ${dish}=    Fake Dish
    Should Not Be Empty    ${dish}

Fake Drink With Turkish Locale
    [Documentation]    Verify the locale argument works for food keywords.
    ${drink}=    Fake Drink    locale=TR
    Should Not Be Empty    ${drink}

Fake Fruit Returns Non-Empty String
    [Documentation]    Verify Fake Fruit returns a non-empty string.
    ${fruit}=    Fake Fruit
    Should Not Be Empty    ${fruit}

# ---------------------------------------------------------------------------
# Text
# ---------------------------------------------------------------------------

Text Keywords Return Expected Types
    [Documentation]    Every Text keyword with default and non-default arguments.
    [Template]    Keyword Should Return Typed Value
    str     Fake Word
    str     Fake Word          locale=TR
    list    Fake Words
    list    Fake Words         quantity=3
    list    Fake Words         locale=TR
    list    Fake Words         quantity=3    locale=TR
    str     Fake Sentence
    str     Fake Sentence      locale=TR
    list    Fake Sentences
    list    Fake Sentences     quantity=2
    list    Fake Sentences     locale=TR
    list    Fake Sentences     quantity=2    locale=TR
    str     Fake Paragraph
    str     Fake Paragraph     sentences=2
    str     Fake Paragraph     locale=TR
    str     Fake Paragraph     sentences=2    locale=TR
    str     Fake Color
    str     Fake Color         locale=TR
    str     Fake Hex Color
    tuple   Fake RGB Color
    str     Fake Quote
    str     Fake Quote         locale=TR
    str     Fake Text Title
    str     Fake Text Title    locale=TR
    str     Fake Answer
    str     Fake Answer        locale=TR
    list    Fake Alphabet
    list    Fake Alphabet      locale=TR

Fake Word Returns Non-Empty String
    [Documentation]    Verify Fake Word returns a non-empty string.
    ${word}=    Fake Word
    Should Not Be Empty    ${word}

Fake Words Honours Quantity
    [Documentation]    Verify Fake Words returns exactly quantity words.
    ${default}=    Fake Words
    Length Should Be    ${default}    5
    ${words}=    Fake Words    quantity=3
    Length Should Be    ${words}    3

Fake Sentences Honours Quantity
    [Documentation]    Verify Fake Sentences returns exactly quantity sentences.
    ${default}=    Fake Sentences
    Length Should Be    ${default}    3
    ${sentences}=    Fake Sentences    quantity=2    locale=TR
    Length Should Be    ${sentences}    2

Fake Paragraph Honours Sentence Count
    [Documentation]    Verify a longer paragraph is produced for a larger sentence count.
    ${short}=    Fake Paragraph    sentences=1
    ${long}=    Fake Paragraph    sentences=30
    ${short_len}=    Get Length    ${short}
    ${long_len}=    Get Length    ${long}
    Should Be True    ${long_len} > ${short_len}

Fake Hex Color Has Expected Format
    [Documentation]    Verify Fake Hex Color looks like #RRGGBB.
    ${color}=    Fake Hex Color
    Should Match Regexp    ${color}    ^#[0-9a-fA-F]{6}$

Fake RGB Color Has Three Channels
    [Documentation]    Verify Fake RGB Color returns three values in 0-255.
    ${rgb}=    Fake RGB Color
    Length Should Be    ${rgb}    3
    FOR    ${channel}    IN    @{rgb}
        Should Be True    0 <= ${channel} <= 255
    END

Fake Alphabet Has Letters
    [Documentation]    Verify Fake Alphabet returns a list with multiple characters.
    ${letters}=    Fake Alphabet
    ${count}=    Get Length    ${letters}
    Should Be True    ${count} >= 20

Text Keywords Reject Invalid Arguments
    [Documentation]    Invalid numeric and locale arguments must raise an error.
    [Template]    Keyword Should Fail
    Fake Words        quantity=abc
    Fake Sentences    quantity=abc
    Fake Paragraph    sentences=abc
    Fake Word         locale=ZZ

Fake Level Follows Locale
    [Documentation]    Verify Fake Level accepts a locale and returns a non-empty word.
    ${level}=    Fake Level    locale=TR
    Should Not Be Empty    ${level}

# ---------------------------------------------------------------------------
# Numeric
# ---------------------------------------------------------------------------

Numeric Keywords Return Expected Types
    [Documentation]    Every Numeric keyword with default and non-default arguments.
    [Template]    Keyword Should Return Typed Value
    int       Fake Integer
    int       Fake Integer           start=10
    int       Fake Integer           end=100
    int       Fake Integer           start=-50    end=50
    float     Fake Float
    float     Fake Float             start=1.0    end=100.0
    float     Fake Float             precision=2
    float     Fake Float             start=1.0    end=100.0    precision=2
    complex   Fake Complex Number
    complex   Fake Complex Number    start_real=1.0    end_real=2.0
    complex   Fake Complex Number    start_imag=1.0    end_imag=2.0
    complex   Fake Complex Number    start_real=1.0    end_real=2.0    start_imag=3.0    end_imag=4.0
    str       Fake Decimal Number
    str       Fake Decimal Number    start=1.0
    str       Fake Decimal Number    end=10.0
    str       Fake Decimal Number    start=1.0    end=10.0
    list      Fake Integers
    list      Fake Integers          start=1
    list      Fake Integers          end=10
    list      Fake Integers          n=5
    list      Fake Integers          start=1    end=10    n=5
    list      Fake Floats
    list      Fake Floats            n=5
    list      Fake Floats            start=1.0
    list      Fake Floats            end=10.0
    list      Fake Floats            n=5    start=1.0    end=10.0

Fake Integer Honours Range
    [Documentation]    Verify Fake Integer stays within start and end.
    FOR    ${index}    IN RANGE    20
        ${n}=    Fake Integer    start=5    end=10
        Should Be True    5 <= ${n} <= 10
    END
    ${exact}=    Fake Integer    start=7    end=7
    Should Be Equal As Integers    ${exact}    7

Fake Integer Accepts Negative Range
    [Documentation]    Verify Fake Integer supports negative bounds.
    ${n}=    Fake Integer    start=-50    end=-40
    Should Be True    -50 <= ${n} <= -40

Fake Float Is In Range
    [Documentation]    Verify Fake Float returns a value inside the unit range.
    ${f}=    Fake Float
    Should Be True    0.0 <= ${f} <= 1.0

Fake Float Honours Range
    [Documentation]    Verify Fake Float stays within start and end.
    ${f}=    Fake Float    start=10.0    end=11.0
    Should Be True    10.0 <= ${f} <= 11.0

Fake Float Honours Precision
    [Documentation]    Verify Fake Float rounds to the requested number of decimals.
    ${f}=    Fake Float    start=1.0    end=100.0    precision=2
    ${decimals}=    Evaluate    len(str($f).split('.')[-1])
    Should Be True    ${decimals} <= 2

Fake Complex Number Honours Parts
    [Documentation]    Verify the real and imaginary parts stay within their ranges.
    ${c}=    Fake Complex Number    start_real=10.0    end_real=11.0    start_imag=20.0    end_imag=21.0
    Should Be True    10.0 <= ${c.real} <= 11.0
    Should Be True    20.0 <= ${c.imag} <= 21.0

Fake Decimal Number Honours Range
    [Documentation]    Verify Fake Decimal Number stays within start and end.
    ${d}=    Fake Decimal Number    start=5.0    end=6.0
    Should Be True    5.0 <= float('${d}') <= 6.0

Fake Integers Honours Count And Range
    [Documentation]    Verify Fake Integers returns n values within start and end.
    ${default}=    Fake Integers
    Length Should Be    ${default}    10
    ${numbers}=    Fake Integers    start=1    end=5    n=8
    Length Should Be    ${numbers}    8
    FOR    ${n}    IN    @{numbers}
        Should Be True    1 <= ${n} <= 5
    END

Fake Floats Honours Count And Range
    [Documentation]    Verify Fake Floats returns n values within start and end.
    ${default}=    Fake Floats
    Length Should Be    ${default}    10
    ${numbers}=    Fake Floats    n=6    start=2.0    end=3.0
    Length Should Be    ${numbers}    6
    FOR    ${n}    IN    @{numbers}
        Should Be True    2.0 <= ${n} <= 3.0
    END

Numeric Keywords Reject Invalid Arguments
    [Documentation]    Non-numeric arguments must raise an error.
    [Template]    Keyword Should Fail
    Fake Integer           start=abc
    Fake Float             precision=abc
    Fake Integers          n=abc
    Fake Floats            n=abc
    Fake Complex Number    start_real=abc
    Fake Decimal Number    start=abc

Numeric Parity Keywords Return Expected Types
    [Documentation]    Numeric keywords added from mimesis with their count and range arguments.
    [Template]    Keyword Should Return Typed Value
    list    Fake Complexes
    list    Fake Complexes      n=3    start_real=1.0    end_real=2.0    start_imag=3.0    end_imag=4.0
    list    Fake Decimals
    list    Fake Decimals       n=3    end=10
    list    Fake Matrix
    list    Fake Matrix         m=2    n=3    num_type=INTEGER
    list    Fake Matrix         m=2    n=2    num_type=DECIMAL
    int     Fake Increment
    int     Fake Increment      accumulator=robot_numeric

Fake Complexes Honours Count And Parts
    [Documentation]    Verify the requested count and the real and imaginary ranges.
    ${values}=    Fake Complexes    n=3    start_real=1.0    end_real=2.0    start_imag=3.0    end_imag=4.0
    Length Should Be    ${values}    3
    FOR    ${value}    IN    @{values}
        Should Be True    1.0 <= ${value.real} <= 2.0
        Should Be True    3.0 <= ${value.imag} <= 4.0
    END

Fake Decimals Honours Count And Range
    [Documentation]    Verify Fake Decimals returns n numeric strings within the range.
    ${values}=    Fake Decimals    n=5    end=10
    Length Should Be    ${values}    5
    FOR    ${value}    IN    @{values}
        Should Be True    0 <= float('${value}') <= 10
    END

Fake Matrix Honours Shape And Type
    [Documentation]    Verify the matrix has m rows of n integers when num_type is INTEGER.
    ${matrix}=    Fake Matrix    m=2    n=3    num_type=INTEGER
    Length Should Be    ${matrix}    2
    FOR    ${row}    IN    @{matrix}
        Length Should Be    ${row}    3
        Should Be True    isinstance(${row}[0], int)
    END

Fake Increment Advances For The Same Accumulator
    [Documentation]    Verify repeated calls with the same accumulator return increasing values.
    ${first}=    Fake Increment    accumulator=robot_counter
    ${second}=    Fake Increment    accumulator=robot_counter
    Should Be True    ${second} > ${first}

Numeric Parity Keywords Reject Invalid Arguments
    [Documentation]    Unknown matrix number type must raise an error.
    [Template]    Keyword Should Fail
    Fake Matrix    num_type=NOPE

# ---------------------------------------------------------------------------
# Hardware
# ---------------------------------------------------------------------------

Hardware Keywords Return Expected Types
    [Documentation]    Every Hardware keyword returns a non-empty string.
    [Template]    Keyword Should Return Typed Value
    str     Fake CPU
    str     Fake CPU Codename
    str     Fake CPU Frequency
    str     Fake GPU
    str     Fake Manufacturer
    str     Fake Phone Model
    str     Fake RAM Size
    str     Fake RAM Type
    str     Fake Screen Resolution
    str     Fake Screen Size
    str     Fake SSD Or HDD

Fake CPU Returns Non-Empty String
    [Documentation]    Verify Fake CPU returns a non-empty string.
    ${cpu}=    Fake CPU
    Should Not Be Empty    ${cpu}

Fake RAM Size Returns Non-Empty String
    [Documentation]    Verify Fake RAM Size returns a non-empty string.
    ${ram}=    Fake RAM Size
    Should Not Be Empty    ${ram}

Fake Screen Resolution Contains X
    [Documentation]    Verify Fake Screen Resolution looks like WIDTHxHEIGHT.
    ${res}=    Fake Screen Resolution
    Should Match Regexp    ${res}    \\d+\\s*[x×]\\s*\\d+

Fake Generation Returns Non-Empty String
    [Documentation]    Verify Fake Generation returns a generation label.
    ${generation}=    Fake Generation
    Should Not Be Empty    ${generation}

# ---------------------------------------------------------------------------
# Transport
# ---------------------------------------------------------------------------

Transport Keywords Return Expected Types
    [Documentation]    Every Transport keyword returns a non-empty string.
    [Template]    Keyword Should Return Typed Value
    str     Fake Car
    str     Fake Airplane
    str     Fake Vehicle Manufacturer
    str     Fake Vehicle Registration Code

Fake Car Returns Non-Empty String
    [Documentation]    Verify Fake Car returns a non-empty string.
    ${car}=    Fake Car
    Should Not Be Empty    ${car}

Fake Vehicle Registration Code Returns Non-Empty String
    [Documentation]    Verify Fake Vehicle Registration Code returns a short non-empty code.
    ${code}=    Fake Vehicle Registration Code
    Should Match Regexp    ${code}    ^[A-Z]{1,4}$

# ---------------------------------------------------------------------------
# Development
# ---------------------------------------------------------------------------

Development Keywords Return Expected Types
    [Documentation]    Every Development keyword returns a value of the documented type.
    [Template]    Keyword Should Return Typed Value
    bool    Fake Boolean
    str     Fake Calver
    str     Fake OS
    str     Fake Programming Language
    str     Fake Software License
    str     Fake System Quality Attribute
    str     Fake Version

Fake Programming Language Returns Non-Empty String
    [Documentation]    Verify Fake Programming Language returns a non-empty string.
    ${lang}=    Fake Programming Language
    Should Not Be Empty    ${lang}

Fake Version Has Dotted Format
    [Documentation]    Verify Fake Version returns a dotted numeric version.
    ${version}=    Fake Version
    Should Match Regexp    ${version}    ^\\d+\\.\\d+\\.\\d+

Fake Calver Has Dotted Format
    [Documentation]    Verify Fake Calver returns a dotted calendar version.
    ${calver}=    Fake Calver
    Should Match Regexp    ${calver}    ^\\d{4}\\.\\d+\\.\\d+

Fake Boolean Is Boolean
    [Documentation]    Verify Fake Boolean returns True or False.
    ${value}=    Fake Boolean
    Should Be True    $value is True or $value is False

Fake Stage Returns Non-Empty String
    [Documentation]    Verify Fake Stage returns a development stage name.
    ${stage}=    Fake Stage
    Should Not Be Empty    ${stage}

# ---------------------------------------------------------------------------
# Science
# ---------------------------------------------------------------------------

Science Keywords Return Expected Types
    [Documentation]    Every Science keyword with default and non-default arguments.
    [Template]    Keyword Should Return Typed Value
    str     Fake Chemical Element
    str     Fake DNA Sequence
    str     Fake DNA Sequence    length=20
    str     Fake RNA Sequence
    str     Fake RNA Sequence    length=20

Fake Chemical Element Returns Non-Empty String
    [Documentation]    Verify Fake Chemical Element returns a non-empty string.
    ${element}=    Fake Chemical Element
    Should Not Be Empty    ${element}

Fake DNA Sequence Honours Length
    [Documentation]    Verify Fake DNA Sequence uses only A, C, G, T and the requested length.
    ${default}=    Fake DNA Sequence
    Length Should Be    ${default}    10
    ${dna}=    Fake DNA Sequence    length=25
    Length Should Be    ${dna}    25
    Should Match Regexp    ${dna}    ^[ACGT]+$

Fake RNA Sequence Honours Length
    [Documentation]    Verify Fake RNA Sequence uses only A, C, G, U and the requested length.
    ${default}=    Fake RNA Sequence
    Length Should Be    ${default}    10
    ${rna}=    Fake RNA Sequence    length=25
    Length Should Be    ${rna}    25
    Should Match Regexp    ${rna}    ^[ACGU]+$

# ---------------------------------------------------------------------------
# Path
# ---------------------------------------------------------------------------

Path Keywords Return Expected Types
    [Documentation]    Every Path keyword returns a non-empty string.
    [Template]    Keyword Should Return Typed Value
    str     Fake Root Path
    str     Fake Home Path
    str     Fake User Path
    str     Fake Users Path
    str     Fake Dev Dir
    str     Fake Project Dir

Fake Users Path Returns Non-Empty String
    [Documentation]    Verify Fake Users Path returns a non-empty string.
    ${path}=    Fake Users Path
    Should Not Be Empty    ${path}

# ---------------------------------------------------------------------------
# Locale override across every locale-dependent keyword
# ---------------------------------------------------------------------------

Every Locale Dependent Keyword Accepts Every Test Locale
    [Documentation]    Each locale-dependent keyword must work for each locale in ${LOCALES}.
    [Template]    Keyword Should Work For Every Locale
    str     Fake Academic Degree
    str     Fake Address
    str     Fake Answer
    str     Fake Bank Account
    str     Fake City
    str     Fake Color
    str     Fake Continent
    str     Fake Country
    str     Fake Country Code
    str     Fake Currency Code
    str     Fake Currency Symbol
    str     Fake Day Of Week
    str     Fake Dish
    str     Fake Drink
    str     Fake Email
    str     Fake First Name
    str     Fake Fruit
    str     Fake Full Name
    str     Fake Gender
    str     Fake Language
    str     Fake Last Name
    str     Fake Month
    str     Fake Nationality
    str     Fake Occupation
    str     Fake Paragraph
    str     Fake Periodicity
    str     Fake Phone Number
    str     Fake Quote
    str     Fake Secondary Address
    str     Fake Sentence
    str     Fake Spice
    str     Fake State
    str     Fake Stock Name
    str     Fake Stock Ticker
    str     Fake Street Name
    str     Fake Street Suffix
    str     Fake Text Title
    str     Fake Title
    str     Fake University
    str     Fake Vegetable
    str     Fake Word
    str     Fake Zip Code
    list    Fake Alphabet
    list    Fake Sentences
    list    Fake Words

Locale Resolution Is Case Insensitive
    [Documentation]    Verify locale codes are accepted in any case and as short prefixes.
    ${lower}=    Fake City    locale=tr
    ${upper}=    Fake City    locale=TR
    ${prefix}=    Fake City    locale=ar
    Should Not Be Empty    ${lower}
    Should Not Be Empty    ${upper}
    Should Not Be Empty    ${prefix}

Invalid Locale Raises Error For Every Locale Dependent Keyword
    [Documentation]    An unknown locale must raise an error instead of silently falling back.
    [Template]    Keyword Should Fail
    Fake Academic Degree    locale=ZZ
    Fake City               locale=ZZ
    Fake Currency Code      locale=ZZ
    Fake Dish               locale=ZZ
    Fake Email              locale=ZZ
    Fake Month              locale=ZZ
    Fake Word               locale=ZZ

# ---------------------------------------------------------------------------
# Seed
# ---------------------------------------------------------------------------

Set Seed Makes Generation Reproducible
    [Documentation]    Verify Set Seed resets the generators so equal seeds give equal data.
    Set Seed    42
    ${first_name_a}=    Fake First Name
    ${uuid_a}=    Fake UUID
    ${int_a}=    Fake Integer
    Set Seed    42
    ${first_name_b}=    Fake First Name
    ${uuid_b}=    Fake UUID
    ${int_b}=    Fake Integer
    Should Be Equal    ${first_name_a}    ${first_name_b}
    Should Be Equal    ${uuid_a}    ${uuid_b}
    Should Be Equal    ${int_a}    ${int_b}

Different Seeds Give Different Data
    [Documentation]    Verify different seeds do not yield identical output.
    Set Seed    1
    ${a}=    Fake Token Hex
    Set Seed    2
    ${b}=    Fake Token Hex
    Should Not Be Equal    ${a}    ${b}

Seeded Keyword With Locale Override Keeps Advancing
    [Documentation]    With a seed set, repeated locale-override calls must not return one fixed value.
    Set Seed    7
    @{names}=    Create List
    FOR    ${index}    IN RANGE    10
        ${name}=    Fake First Name    locale=TR
        Append To List    ${names}    ${name}
    END
    ${unique}=    Evaluate    len(set($names))
    Should Be True    ${unique} > 1

Seeded Locale Override Is Reproducible
    [Documentation]    Verify equal seeds give the same sequence for locale-override calls.
    Set Seed    11
    ${first}=    Evaluate    []
    FOR    ${index}    IN RANGE    5
        ${name}=    Fake First Name    locale=TR
        Append To List    ${first}    ${name}
    END
    Set Seed    11
    ${second}=    Evaluate    []
    FOR    ${index}    IN RANGE    5
        ${name}=    Fake First Name    locale=TR
        Append To List    ${second}    ${name}
    END
    Should Be Equal    ${first}    ${second}

Seeded Age And Chemical Element Keep Advancing
    [Documentation]    Verify keywords that used to restart the RNG now produce varied values.
    Set Seed    3
    @{ages}=    Create List
    @{elements}=    Create List
    FOR    ${index}    IN RANGE    30
        ${age}=    Fake Age
        ${element}=    Fake Chemical Element
        Append To List    ${ages}    ${age}
        Append To List    ${elements}    ${element}
    END
    ${unique_ages}=    Evaluate    len(set($ages))
    ${unique_elements}=    Evaluate    len(set($elements))
    Should Be True    ${unique_ages} > 1
    Should Be True    ${unique_elements} > 1

*** Keywords ***
Split String
    [Documentation]    Split a string by a separator and return a list.
    [Arguments]    ${string}    ${separator}
    ${parts}=    Evaluate    '${string}'.split('${separator}')
    RETURN    ${parts}

Remove Hyphens
    [Documentation]    Return the given string without any hyphens.
    [Arguments]    ${text}
    ${clean}=    Evaluate    $text.replace('-', '')
    RETURN    ${clean}

Run Keyword With Named Arguments
    [Documentation]    Run a keyword, treating every ``name=value`` item in args as a named argument.
    ...                Named arguments inside ``@{args}`` are otherwise passed positionally.
    [Arguments]    ${keyword}    @{args}
    ${named}=    Evaluate    dict(arg.split('=', 1) for arg in $args)
    ${value}=    Run Keyword    ${keyword}    &{named}
    RETURN    ${value}

Keyword Should Return Typed Value
    [Documentation]    Run a keyword and verify the Python type name (and non-emptiness for containers).
    [Arguments]    ${expected_type}    ${keyword}    @{args}
    ${value}=    Run Keyword With Named Arguments    ${keyword}    @{args}
    ${actual_type}=    Evaluate    type($value).__name__
    Should Be Equal    ${actual_type}    ${expected_type}    ${keyword} ${args}: unexpected type
    IF    '${expected_type}' in ['str', 'list', 'dict', 'tuple', 'bytes']
        Should Not Be Empty    ${value}    ${keyword} ${args}: empty value
    END

Keyword Should Work For Every Locale
    [Documentation]    Run a locale-dependent keyword once per locale in ${LOCALES}.
    [Arguments]    ${expected_type}    ${keyword}
    FOR    ${locale}    IN    @{LOCALES}
        Keyword Should Return Typed Value    ${expected_type}    ${keyword}    locale=${locale}
    END

Keyword Should Fail
    [Documentation]    Verify that running a keyword with the given arguments raises an error.
    [Arguments]    ${keyword}    @{args}
    Run Keyword And Expect Error    *    Run Keyword With Named Arguments    ${keyword}    @{args}

Fake Hash Should Have Length
    [Documentation]    Verify Fake Hash returns a digest of the expected length.
    [Arguments]    ${algorithm}    ${length}
    ${hash}=    Fake Hash    algorithm=${algorithm}
    Length Should Be    ${hash}    ${length}
