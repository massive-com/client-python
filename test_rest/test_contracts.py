from massive.rest.models import OptionsContract, Underlying
from base import BaseTest


class ContractsTest(BaseTest):
    def test_get_options_contract(self):
        contract = self.c.get_options_contract("OEVRI240119C00002500")
        expected = OptionsContract(
            additional_underlyings=None,
            cfi="OCASPS",
            contract_type="call",
            correction=None,
            exercise_style="american",
            expiration_date="2024-01-19",
            primary_exchange="BATO",
            shares_per_contract=100,
            strike_price=2.5,
            ticker="O:EVRI240119C00002500",
            underlying_ticker="EVRI",
        )
        self.assertEqual(contract, expected)

    def test_list_options_contracts(self):
        contracts = [c for c in self.c.list_options_contracts()]
        expected = [
            OptionsContract(
                additional_underlyings=None,
                cfi="OCASPS",
                contract_type="call",
                correction=None,
                exercise_style="american",
                expiration_date="2022-05-20",
                primary_exchange="BATO",
                shares_per_contract=100,
                strike_price=65,
                ticker="O:A220520C00065000",
                underlying_ticker="A",
            ),
            OptionsContract(
                additional_underlyings=None,
                cfi="OCASPS",
                contract_type="call",
                correction=None,
                exercise_style="american",
                expiration_date="2022-05-20",
                primary_exchange="BATO",
                shares_per_contract=100,
                strike_price=70,
                ticker="O:A220520C00070000",
                underlying_ticker="A",
            ),
            OptionsContract(
                additional_underlyings=None,
                cfi="OCASPS",
                contract_type="call",
                correction=None,
                exercise_style="american",
                expiration_date="2022-05-20",
                primary_exchange="BATO",
                shares_per_contract=100,
                strike_price=75,
                ticker="O:A220520C00075000",
                underlying_ticker="A",
            ),
            OptionsContract(
                additional_underlyings=None,
                cfi="OCASPS",
                contract_type="call",
                correction=None,
                exercise_style="american",
                expiration_date="2022-05-20",
                primary_exchange="BATO",
                shares_per_contract=100,
                strike_price=80,
                ticker="O:A220520C00080000",
                underlying_ticker="A",
            ),
            OptionsContract(
                additional_underlyings=None,
                cfi="OCASPS",
                contract_type="call",
                correction=None,
                exercise_style="american",
                expiration_date="2022-05-20",
                primary_exchange="BATO",
                shares_per_contract=100,
                strike_price=85,
                ticker="O:A220520C00085000",
                underlying_ticker="A",
            ),
            OptionsContract(
                additional_underlyings=None,
                cfi="OCASPS",
                contract_type="call",
                correction=None,
                exercise_style="american",
                expiration_date="2022-05-20",
                primary_exchange="BATO",
                shares_per_contract=100,
                strike_price=90,
                ticker="O:A220520C00090000",
                underlying_ticker="A",
            ),
            OptionsContract(
                additional_underlyings=None,
                cfi="OCASPS",
                contract_type="call",
                correction=None,
                exercise_style="american",
                expiration_date="2022-05-20",
                primary_exchange="BATO",
                shares_per_contract=100,
                strike_price=95,
                ticker="O:A220520C00095000",
                underlying_ticker="A",
            ),
            OptionsContract(
                additional_underlyings=None,
                cfi="OCASPS",
                contract_type="call",
                correction=None,
                exercise_style="american",
                expiration_date="2022-05-20",
                primary_exchange="BATO",
                shares_per_contract=100,
                strike_price=100,
                ticker="O:A220520C00100000",
                underlying_ticker="A",
            ),
            OptionsContract(
                additional_underlyings=None,
                cfi="OCASPS",
                contract_type="call",
                correction=None,
                exercise_style="american",
                expiration_date="2022-05-20",
                primary_exchange="BATO",
                shares_per_contract=100,
                strike_price=105,
                ticker="O:A220520C00105000",
                underlying_ticker="A",
            ),
            OptionsContract(
                additional_underlyings=None,
                cfi="OCASPS",
                contract_type="call",
                correction=None,
                exercise_style="american",
                expiration_date="2022-05-20",
                primary_exchange="BATO",
                shares_per_contract=100,
                strike_price=110,
                ticker="O:A220520C00110000",
                underlying_ticker="A",
            ),
            OptionsContract(
                additional_underlyings=None,
                cfi="OCASPS",
                contract_type="call",
                correction=None,
                exercise_style="american",
                expiration_date="2022-05-20",
                primary_exchange="BATO",
                shares_per_contract=100,
                strike_price=115,
                ticker="O:A220520C00115000",
                underlying_ticker="A",
            ),
            OptionsContract(
                additional_underlyings=None,
                cfi="OCASPS",
                contract_type="call",
                correction=None,
                exercise_style="american",
                expiration_date="2022-05-20",
                primary_exchange="BATO",
                shares_per_contract=100,
                strike_price=120,
                ticker="O:A220520C00120000",
                underlying_ticker="A",
            ),
            OptionsContract(
                additional_underlyings=None,
                cfi="OCASPS",
                contract_type="call",
                correction=None,
                exercise_style="american",
                expiration_date="2022-05-20",
                primary_exchange="BATO",
                shares_per_contract=100,
                strike_price=125,
                ticker="O:A220520C00125000",
                underlying_ticker="A",
            ),
            OptionsContract(
                additional_underlyings=None,
                cfi="OCASPS",
                contract_type="call",
                correction=None,
                exercise_style="american",
                expiration_date="2022-05-20",
                primary_exchange="BATO",
                shares_per_contract=100,
                strike_price=130,
                ticker="O:A220520C00130000",
                underlying_ticker="A",
            ),
            OptionsContract(
                additional_underlyings=None,
                cfi="OCASPS",
                contract_type="call",
                correction=None,
                exercise_style="american",
                expiration_date="2022-05-20",
                primary_exchange="BATO",
                shares_per_contract=100,
                strike_price=135,
                ticker="O:A220520C00135000",
                underlying_ticker="A",
            ),
            OptionsContract(
                additional_underlyings=None,
                cfi="OCASPS",
                contract_type="call",
                correction=None,
                exercise_style="american",
                expiration_date="2022-05-20",
                primary_exchange="BATO",
                shares_per_contract=100,
                strike_price=140,
                ticker="O:A220520C00140000",
                underlying_ticker="A",
            ),
            OptionsContract(
                additional_underlyings=None,
                cfi="OCASPS",
                contract_type="call",
                correction=None,
                exercise_style="american",
                expiration_date="2022-05-20",
                primary_exchange="BATO",
                shares_per_contract=100,
                strike_price=145,
                ticker="O:A220520C00145000",
                underlying_ticker="A",
            ),
            OptionsContract(
                additional_underlyings=None,
                cfi="OCASPS",
                contract_type="call",
                correction=None,
                exercise_style="american",
                expiration_date="2022-05-20",
                primary_exchange="BATO",
                shares_per_contract=100,
                strike_price=150,
                ticker="O:A220520C00150000",
                underlying_ticker="A",
            ),
            OptionsContract(
                additional_underlyings=None,
                cfi="OCASPS",
                contract_type="call",
                correction=None,
                exercise_style="american",
                expiration_date="2022-05-20",
                primary_exchange="BATO",
                shares_per_contract=100,
                strike_price=155,
                ticker="O:A220520C00155000",
                underlying_ticker="A",
            ),
            OptionsContract(
                additional_underlyings=None,
                cfi="OCASPS",
                contract_type="call",
                correction=None,
                exercise_style="american",
                expiration_date="2022-05-20",
                primary_exchange="BATO",
                shares_per_contract=100,
                strike_price=160,
                ticker="O:A220520C00160000",
                underlying_ticker="A",
            ),
        ]
        self.assertEqual(contracts, expected)

    def test_get_options_contract_kpi_binary(self):
        contract = self.c.get_options_contract("O:KAAPL270205C00001200")
        expected = OptionsContract(
            additional_underlyings=[
                Underlying(amount=1, type="currency", underlying="USD")
            ],
            cfi="OCEMCS",
            contract_type="call",
            exercise_style="european",
            expiration_date="2027-02-05",
            primary_exchange="XCBO",
            shares_per_contract=1,
            strike_price=1.2,
            ticker="O:KAAPL270205C00001200",
            underlying_ticker="KAAPL",
            type="binary",
            underlying_type="kpi",
            company_ticker="AAPL",
            metric="Earnings Per Share ($/share)",
            reporting_period="2027Q1",
            report_time="PM",
            scale=1,
        )
        self.assertEqual(contract, expected)
        self.assertEqual(contract.type, "binary")
        self.assertEqual(contract.underlying_type, "kpi")
        self.assertEqual(contract.company_ticker, "AAPL")
        self.assertEqual(contract.metric, "Earnings Per Share ($/share)")
        self.assertEqual(contract.reporting_period, "2027Q1")
        self.assertEqual(contract.report_time, "PM")
        self.assertEqual(contract.scale, 1)

    def test_get_options_contract_equity_binary(self):
        contract = self.c.get_options_contract(
            "O:B1VDA261120C00160000", as_of="2026-11-19"
        )
        expected = OptionsContract(
            additional_underlyings=[
                Underlying(amount=100, type="currency", underlying="USD")
            ],
            cfi="OCESCS",
            contract_type="call",
            exercise_style="european",
            expiration_date="2026-11-20",
            primary_exchange="XASE",
            shares_per_contract=100,
            strike_price=160,
            ticker="O:B1VDA261120C00160000",
            underlying_ticker="NVDA",
            type="binary",
            underlying_type="equity",
        )
        self.assertEqual(contract, expected)
        self.assertEqual(contract.type, "binary")
        self.assertEqual(contract.underlying_type, "equity")
        self.assertIsNone(contract.company_ticker)
        self.assertIsNone(contract.scale)

    def test_get_options_contract_standard_has_no_binary_fields(self):
        contract = self.c.get_options_contract("OEVRI240119C00002500")
        for field in (
            "type",
            "underlying_type",
            "company_ticker",
            "metric",
            "reporting_period",
            "report_time",
            "scale",
        ):
            self.assertIsNone(getattr(contract, field))
