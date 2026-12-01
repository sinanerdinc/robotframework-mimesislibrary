"""Unit tests for MimesisLibrary keywords.

Each provider module is tested independently to verify that:
- Keywords return values of the expected type.
- Per-keyword locale override works correctly.
- Seed produces reproducible results.
- Invalid locale raises a ValueError.
"""

import pytest

from MimesisLibrary import MimesisLibrary


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------

@pytest.fixture(scope="module")
def lib() -> MimesisLibrary:
    """Return a shared MimesisLibrary instance with the default English locale."""
    return MimesisLibrary(locale="en")


@pytest.fixture(scope="module")
def lib_seeded() -> MimesisLibrary:
    """Return a seeded MimesisLibrary instance for reproducibility tests."""
    return MimesisLibrary(locale="en", seed=42)


# ---------------------------------------------------------------------------
# Person keywords
# ---------------------------------------------------------------------------

class TestPersonKeywords:
    def test_fake_first_name_returns_string(self, lib):
        assert isinstance(lib.fake_first_name(), str)
        assert len(lib.fake_first_name()) > 0

    def test_fake_first_name_locale_override(self, lib):
        # Arabic and French names should both be non-empty strings
        ar_name = lib.fake_first_name(locale="ar")
        fr_name = lib.fake_first_name(locale="fr")
        assert isinstance(ar_name, str) and len(ar_name) > 0
        assert isinstance(fr_name, str) and len(fr_name) > 0

    def test_fake_last_name_returns_string(self, lib):
        assert isinstance(lib.fake_last_name(), str)

    def test_fake_full_name_returns_string(self, lib):
        name = lib.fake_full_name()
        assert isinstance(name, str)
        # Full name should contain at least one space
        assert " " in name

    def test_fake_email_contains_at(self, lib):
        assert "@" in lib.fake_email()

    def test_fake_username_returns_string(self, lib):
        assert isinstance(lib.fake_username(), str)

    def test_fake_password_default_length(self, lib):
        pw = lib.fake_password()
        assert isinstance(pw, str)
        assert len(pw) == 16

    def test_fake_password_custom_length(self, lib):
        pw = lib.fake_password(length=32)
        assert len(pw) == 32

    def test_fake_age_within_range(self, lib):
        age = lib.fake_age(minimum=20, maximum=25)
        assert isinstance(age, int)
        assert 20 <= age <= 25

    def test_fake_phone_number_returns_string(self, lib):
        assert isinstance(lib.fake_phone_number(), str)

    def test_fake_phone_number_e164_format(self, lib):
        phone = lib.fake_phone_number(locale="tr", e164=True)
        assert phone.startswith("+") and phone[1:].isdigit()

    def test_fake_patronymic_supported_locale(self, lib):
        assert len(lib.fake_patronymic(locale="ru")) > 0

    def test_fake_patronymic_unsupported_locale_returns_none(self, lib):
        assert lib.fake_patronymic(locale="en") is None

    def test_fake_blood_type_valid(self, lib):
        blood = lib.fake_blood_type()
        assert any(t in blood for t in ["A", "B", "O", "AB"])


# ---------------------------------------------------------------------------
# Address keywords
# ---------------------------------------------------------------------------

class TestAddressKeywords:
    def test_fake_secondary_address_returns_string(self, lib):
        result = lib.fake_secondary_address()
        assert isinstance(result, str) and len(result) > 0

    def test_fake_city_returns_string(self, lib):
        assert isinstance(lib.fake_city(), str)

    def test_fake_city_locale_override(self, lib):
        city = lib.fake_city(locale="de")
        assert isinstance(city, str) and len(city) > 0

    def test_fake_country_returns_string(self, lib):
        assert isinstance(lib.fake_country(), str)

    def test_fake_zip_code_returns_string(self, lib):
        assert isinstance(lib.fake_zip_code(), str)

    def test_fake_latitude_in_range(self, lib):
        lat = lib.fake_latitude()
        assert isinstance(lat, float)
        assert -90.0 <= lat <= 90.0

    def test_fake_longitude_in_range(self, lib):
        lon = lib.fake_longitude()
        assert isinstance(lon, float)
        assert -180.0 <= lon <= 180.0

    def test_fake_coordinates_returns_dict(self, lib):
        coords = lib.fake_coordinates()
        assert "latitude" in coords
        assert "longitude" in coords


# ---------------------------------------------------------------------------
# Internet keywords
# ---------------------------------------------------------------------------

class TestInternetKeywords:
    def test_fake_ipv4_format(self, lib):
        ip = lib.fake_ipv4()
        parts = ip.split(".")
        assert len(parts) == 4
        assert all(p.isdigit() for p in parts)

    def test_fake_ipv6_returns_string(self, lib):
        assert isinstance(lib.fake_ipv6(), str)

    def test_fake_ipv4_cidr_format(self, lib):
        address, prefix = lib.fake_ipv4_cidr().split("/")
        assert len(address.split(".")) == 4
        assert 0 <= int(prefix) <= 32

    def test_fake_ipv6_cidr_format(self, lib):
        address, prefix = lib.fake_ipv6_cidr().split("/")
        assert ":" in address
        assert 0 <= int(prefix) <= 128

    def test_fake_cloud_region_returns_string(self, lib):
        assert "-" in lib.fake_cloud_region()
        assert "_" in lib.fake_cloud_region(separator="_")

    def test_fake_emoji_returns_string(self, lib):
        assert len(lib.fake_emoji()) > 0

    def test_fake_mac_address_format(self, lib):
        mac = lib.fake_mac_address()
        assert len(mac.split(":")) == 6

    def test_fake_url_returns_string(self, lib):
        url = lib.fake_url()
        assert url.startswith("http")

    def test_fake_domain_name_returns_string(self, lib):
        assert isinstance(lib.fake_domain_name(), str)

    def test_fake_slug_returns_string(self, lib):
        assert isinstance(lib.fake_slug(), str)

    def test_fake_http_method_valid(self, lib):
        method = lib.fake_http_method()
        assert method in {"GET", "POST", "PUT", "DELETE", "PATCH", "HEAD", "OPTIONS", "CONNECT", "TRACE"}

    def test_fake_port_in_range(self, lib):
        port = lib.fake_port()
        assert 0 <= port <= 65535


# ---------------------------------------------------------------------------
# Code keywords
# ---------------------------------------------------------------------------

class TestCodeKeywords:
    def test_fake_ean13_length(self, lib):
        ean = lib.fake_ean()
        assert len(ean) == 13 and ean.isdigit()

    def test_fake_ean8_length(self, lib):
        ean = lib.fake_ean(fmt="EAN8")
        assert len(ean) == 8

    def test_fake_imei_length(self, lib):
        imei = lib.fake_imei()
        assert len(imei) == 15 and imei.isdigit()

    def test_fake_isbn_returns_string(self, lib):
        assert isinstance(lib.fake_isbn(), str)

    def test_fake_pin_default_length(self, lib):
        assert len(lib.fake_pin()) == 4


# ---------------------------------------------------------------------------
# Cryptographic keywords
# ---------------------------------------------------------------------------

class TestCryptographicKeywords:
    def test_fake_uuid_format(self, lib):
        uuid = lib.fake_uuid()
        # UUID v4 format: 8-4-4-4-12
        assert len(uuid) == 36
        parts = uuid.split("-")
        assert len(parts) == 5

    def test_fake_token_hex_length(self, lib):
        token = lib.fake_token_hex(entropy=16)
        assert len(token) == 32  # 16 bytes → 32 hex chars

    def test_fake_jwt_has_three_parts(self, lib):
        assert len(lib.fake_jwt().split(".")) == 3

    def test_fake_api_key_prefix_and_length(self, lib):
        key = lib.fake_api_key(prefix="sk_", length=16)
        assert key.startswith("sk_")
        assert len(key) == len("sk_") + 16

    def test_fake_certificate_fingerprint_is_colon_separated(self, lib):
        fingerprint = lib.fake_certificate_fingerprint(algorithm="sha1")
        assert len(fingerprint.split(":")) == 20

    @pytest.mark.parametrize(
        ("algorithm", "length"),
        [("MD5", 32), ("SHA3_256", 64), ("sha3_512", 128), ("SHAKE128", 64)],
    )
    def test_fake_hash_length(self, lib, algorithm, length):
        assert len(lib.fake_hash(algorithm=algorithm)) == length

    def test_fake_hash_unknown_algorithm_raises_key_error(self, lib):
        with pytest.raises(KeyError):
            lib.fake_hash(algorithm="NOPE")

    def test_fake_md5_length(self, lib):
        assert len(lib.fake_md5()) == 32

    def test_fake_sha256_length(self, lib):
        assert len(lib.fake_sha256()) == 64

    def test_fake_sha512_length(self, lib):
        assert len(lib.fake_sha512()) == 128


# ---------------------------------------------------------------------------
# Datetime keywords
# ---------------------------------------------------------------------------

class TestDatetimeKeywords:
    def test_fake_date_iso_format(self, lib):
        date = lib.fake_date()
        # Should be parseable as ISO date
        from datetime import date as dt_date
        dt_date.fromisoformat(date)

    def test_fake_time_iso_format(self, lib):
        time_str = lib.fake_time()
        from datetime import time as dt_time
        dt_time.fromisoformat(time_str)

    def test_fake_timezone_returns_string(self, lib):
        tz = lib.fake_timezone()
        assert isinstance(tz, str) and "/" in tz

    def test_fake_year_in_range(self, lib):
        year = lib.fake_year(minimum=2000, maximum=2020)
        assert 2000 <= year <= 2020

    def test_fake_past_date_in_range(self, lib):
        from datetime import date, timedelta
        result = date.fromisoformat(lib.fake_past_date(days=10))
        assert date.today() - timedelta(days=10) <= result <= date.today()

    def test_fake_future_date_in_range(self, lib):
        from datetime import date, timedelta
        result = date.fromisoformat(lib.fake_future_date(days=10))
        assert date.today() <= result <= date.today() + timedelta(days=10)

    def test_fake_past_datetime_is_before_now(self, lib):
        from datetime import datetime
        assert datetime.fromisoformat(lib.fake_past_datetime()) <= datetime.now()

    def test_fake_future_datetime_is_after_now(self, lib):
        from datetime import datetime
        assert datetime.fromisoformat(lib.fake_future_datetime()) >= datetime.now()

    def test_fake_month_locale_override(self, lib):
        month = lib.fake_month(locale="tr")
        assert isinstance(month, str) and len(month) > 0


# ---------------------------------------------------------------------------
# Finance keywords
# ---------------------------------------------------------------------------

class TestFinanceKeywords:
    def test_fake_bank_account_returns_string(self, lib):
        # bank() returns the bank name as a string in mimesis 21.x
        result = lib.fake_bank_account()
        assert isinstance(result, str) and len(result) > 0

    def test_fake_currency_code_length(self, lib):
        code = lib.fake_currency_code()
        assert isinstance(code, str) and len(code) == 3

    def test_fake_cryptocurrency_symbol_returns_string(self, lib):
        assert isinstance(lib.fake_cryptocurrency_symbol(), str)

    def test_fake_price_in_range(self, lib):
        price = lib.fake_price(minimum=10.0, maximum=20.0)
        assert isinstance(price, float)
        assert 10.0 <= price <= 20.0

    def test_fake_price_as_decimal(self, lib):
        from decimal import Decimal
        price = lib.fake_price(minimum=10.0, maximum=20.0, precision=3, as_decimal=True)
        assert isinstance(price, Decimal)
        assert -price.as_tuple().exponent <= 3


# ---------------------------------------------------------------------------
# Text keywords
# ---------------------------------------------------------------------------

class TestTextKeywords:
    def test_fake_word_returns_string(self, lib):
        assert isinstance(lib.fake_word(), str)

    def test_fake_word_locale_override(self, lib):
        word = lib.fake_word(locale="tr")
        assert isinstance(word, str) and len(word) > 0

    def test_fake_sentence_ends_with_period(self, lib):
        sentence = lib.fake_sentence()
        # Sentences can end with ., !, ? or a closing quote character
        assert sentence[-1] in {".", "!", "?", '"', "'", "\u201d"}, (
            f"Sentence did not end with punctuation: {sentence!r}"
        )

    def test_fake_hex_color_starts_with_hash(self, lib):
        color = lib.fake_hex_color()
        assert color.startswith("#") and len(color) == 7

    def test_fake_words_returns_list(self, lib):
        words = lib.fake_words(quantity=5)
        assert isinstance(words, list) and len(words) == 5


# ---------------------------------------------------------------------------
# Numeric keywords
# ---------------------------------------------------------------------------

class TestNumericKeywords:
    def test_fake_integer_in_range(self, lib):
        n = lib.fake_integer(start=10, end=20)
        assert 10 <= n <= 20

    def test_fake_float_in_range(self, lib):
        f = lib.fake_float(start=0.0, end=1.0)
        assert 0.0 <= f <= 1.0

    def test_fake_integers_returns_list(self, lib):
        nums = lib.fake_integers(n=5)
        assert isinstance(nums, list) and len(nums) == 5


# ---------------------------------------------------------------------------
# Hardware keywords
# ---------------------------------------------------------------------------

class TestHardwareKeywords:
    def test_fake_cpu_returns_string(self, lib):
        assert isinstance(lib.fake_cpu(), str)

    def test_fake_gpu_returns_string(self, lib):
        assert len(lib.fake_gpu()) > 0

    def test_fake_ram_size_returns_string(self, lib):
        assert isinstance(lib.fake_ram_size(), str)

    def test_fake_screen_resolution_contains_x(self, lib):
        res = lib.fake_screen_resolution()
        assert "x" in res.lower() or "×" in res


# ---------------------------------------------------------------------------
# Transport keywords
# ---------------------------------------------------------------------------

class TestTransportKeywords:
    def test_fake_car_returns_string(self, lib):
        assert isinstance(lib.fake_car(), str)

    def test_fake_vehicle_registration_code_returns_string(self, lib):
        assert len(lib.fake_vehicle_registration_code()) > 0

    def test_fake_airplane_returns_string(self, lib):
        assert isinstance(lib.fake_airplane(), str)


# ---------------------------------------------------------------------------
# Development keywords
# ---------------------------------------------------------------------------

class TestDevelopmentKeywords:
    def test_fake_programming_language_returns_string(self, lib):
        assert isinstance(lib.fake_programming_language(), str)

    def test_fake_os_returns_string(self, lib):
        assert isinstance(lib.fake_os(), str)

    def test_fake_boolean_is_bool(self, lib):
        assert isinstance(lib.fake_boolean(), bool)

    def test_fake_version_contains_dot(self, lib):
        version = lib.fake_version()
        assert "." in version


# ---------------------------------------------------------------------------
# Science keywords
# ---------------------------------------------------------------------------

class TestScienceKeywords:
    def test_fake_chemical_element_returns_string(self, lib):
        assert isinstance(lib.fake_chemical_element(), str)


# ---------------------------------------------------------------------------
# Path keywords
# ---------------------------------------------------------------------------

class TestPathKeywords:
    def test_fake_users_path_returns_string(self, lib):
        assert len(lib.fake_users_path()) > 0


# ---------------------------------------------------------------------------
# Food keywords
# ---------------------------------------------------------------------------

class TestFoodKeywords:
    def test_fake_dish_returns_string(self, lib):
        assert isinstance(lib.fake_dish(), str)

    def test_fake_fruit_locale_override(self, lib):
        fruit = lib.fake_fruit(locale="tr")
        assert isinstance(fruit, str) and len(fruit) > 0

    def test_fake_vegetable_returns_string(self, lib):
        assert isinstance(lib.fake_vegetable(), str)


# ---------------------------------------------------------------------------
# Payment keywords
# ---------------------------------------------------------------------------

class TestPaymentKeywords:
    def test_fake_credit_card_number_digits_only(self, lib):
        cc = lib.fake_credit_card_number()
        assert cc.replace("-", "").replace(" ", "").isdigit()

    def test_fake_cvv_length(self, lib):
        cvv = lib.fake_cvv()
        assert len(cvv) in (3, 4)

    def test_fake_bitcoin_address_returns_string(self, lib):
        assert isinstance(lib.fake_bitcoin_address(), str)


# ---------------------------------------------------------------------------
# Seed reproducibility
# ---------------------------------------------------------------------------

class TestReproducibility:
    def test_seeded_first_name_is_reproducible(self):
        lib1 = MimesisLibrary(locale="en", seed=99)
        lib2 = MimesisLibrary(locale="en", seed=99)
        assert lib1.fake_first_name() == lib2.fake_first_name()

    def test_different_seeds_produce_different_results(self):
        lib1 = MimesisLibrary(locale="en", seed=1)
        lib2 = MimesisLibrary(locale="en", seed=2)
        # Very unlikely (but not impossible) to match — good enough for a smoke test
        results = [lib1.fake_first_name() == lib2.fake_first_name() for _ in range(5)]
        assert not all(results)


class TestSeededLocaleOverride:
    def test_locale_override_keeps_advancing_with_seed(self):
        lib = MimesisLibrary(locale="en", seed=7)
        names = {lib.fake_first_name(locale="tr") for _ in range(10)}
        assert len(names) > 1

    def test_locale_override_is_reproducible_after_set_seed(self):
        lib = MimesisLibrary(locale="en")
        lib.set_seed(11)
        first = [lib.fake_first_name(locale="tr") for _ in range(5)]
        lib.set_seed(11)
        second = [lib.fake_first_name(locale="tr") for _ in range(5)]
        assert first == second

    def test_age_and_chemical_element_keep_advancing_with_seed(self):
        lib = MimesisLibrary(locale="en", seed=3)
        assert len({lib.fake_age() for _ in range(30)}) > 1
        assert len({lib.fake_chemical_element() for _ in range(30)}) > 1


# ---------------------------------------------------------------------------
# Keywords added for mimesis parity
# ---------------------------------------------------------------------------

class TestMimesisParityKeywords:
    @pytest.mark.parametrize(
        "keyword",
        [
        "fake_country_emoji_flag",
        "fake_default_country",
        "fake_iata_code",
        "fake_icao_code",
        "fake_postal_code",
        "fake_federal_subject",
        "fake_prefecture",
        "fake_province",
        "fake_region",
        "fake_birthdate",
        "fake_gender_code",
        "fake_gender_symbol",
        "fake_identifier",
        "fake_asn",
        "fake_content_type",
        "fake_dsn",
        "fake_public_dns",
        "fake_http_request_headers",
        "fake_http_response_headers",
        "fake_query_parameters",
        "fake_query_string",
        "fake_special_ip_v4",
        "fake_top_level_domain",
        "fake_uri",
        "fake_url_path",
        "fake_day_of_month",
        "fake_gmt_offset",
        "fake_duration",
        "fake_formatted_date",
        "fake_formatted_datetime",
        "fake_formatted_time",
        "fake_timestamp",
        "fake_week_date",
        "fake_company",
        "fake_company_type",
        "fake_stock_exchange",
        "fake_cryptocurrency_iso_code",
        "fake_price_in_btc",
        "fake_level",
        "fake_generation",
        "fake_stage",
        "fake_complexes",
        "fake_decimals",
        "fake_matrix",
        "fake_increment",
        "fake_cid",
        "fake_credit_card_owner",
        "fake_mnemonic_phrase",
        ],
    )
    def test_keyword_returns_value_with_defaults(self, lib, keyword):
        assert getattr(lib, keyword)() is not None

    def test_fake_uri_subdomains_are_applied(self, lib):
        assert lib.fake_uri(subdomains="api").startswith("https://api.")

    def test_fake_duration_returns_seconds(self, lib):
        assert lib.fake_duration(min_duration=2, max_duration=2, duration_unit="HOURS") == 7200.0

    def test_fake_price_in_btc_as_decimal(self, lib):
        from decimal import Decimal
        assert isinstance(lib.fake_price_in_btc(as_decimal=True), Decimal)


# ---------------------------------------------------------------------------
# Error handling
# ---------------------------------------------------------------------------

class TestErrorHandling:
    def test_invalid_locale_raises_value_error(self):
        with pytest.raises(ValueError, match="Unknown locale"):
            MimesisLibrary(locale="XX")

    def test_invalid_per_keyword_locale_raises_value_error(self, lib):
        with pytest.raises(ValueError, match="Unknown locale"):
            lib.fake_first_name(locale="ZZ")
