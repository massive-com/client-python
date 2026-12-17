from typing import Optional, List
from ...modelclass import modelclass


@modelclass
class Trade:
    "Trade contains trade data for a specified ticker symbol."

    conditions: Optional[List[int]] = None
    correction: Optional[int] = None
    exchange: Optional[int] = None
    id: Optional[str] = None
    participant_timestamp: Optional[int] = None
    price: Optional[float] = None
    sequence_number: Optional[int] = None
    sip_timestamp: Optional[int] = None
    size: Optional[float] = None
    tape: Optional[int] = None
    trf_id: Optional[int] = None
    trf_timestamp: Optional[int] = None
    decimal_size: Optional[str] = None
    received_timestamp: Optional[int] = None

    @staticmethod
    def from_dict(d):
        return Trade(**d)


@modelclass
class LastTrade:
    """Contains data for the most recent trade for a given ticker symbol."""

    ticker: Optional[str] = None
    trf_timestamp: Optional[int] = None
    sequence_number: Optional[float] = None
    sip_timestamp: Optional[int] = None
    participant_timestamp: Optional[int] = None
    conditions: Optional[List[int]] = None
    correction: Optional[int] = None
    id: Optional[str] = None
    price: Optional[float] = None
    trf_id: Optional[int] = None
    size: Optional[float] = None
    exchange: Optional[int] = None
    tape: Optional[int] = None
    fractional_size: Optional[str] = None

    @staticmethod
    def from_dict(d):
        return LastTrade(
            ticker=d.get("T"),
            trf_timestamp=d.get("f"),
            sequence_number=d.get("q"),
            sip_timestamp=d.get("t"),
            participant_timestamp=d.get("y"),
            conditions=d.get("c"),
            correction=d.get("e"),
            id=d.get("i"),
            price=d.get("p"),
            trf_id=d.get("r"),
            size=d.get("s"),
            exchange=d.get("x"),
            tape=d.get("z"),
            fractional_size=d.get("ds"),
        )


@modelclass
class CryptoTrade:
    "Contains data for a crypto trade."

    conditions: Optional[List[int]] = None
    exchange: Optional[int] = None
    price: Optional[float] = None
    size: Optional[float] = None
    timestamp: Optional[int] = None

    @staticmethod
    def from_dict(d):
        return CryptoTrade(**d)


@modelclass
class OptionsUnusualTrade:
    "An unusual trade for a US options contract."

    ticker: Optional[str] = None
    underlying_ticker: Optional[str] = None
    root: Optional[str] = None
    sip_timestamp: Optional[int] = None
    sequence_number: Optional[int] = None
    price: Optional[float] = None
    size: Optional[int] = None
    exchange: Optional[int] = None
    conditions: Optional[List[int]] = None
    flags: Optional[List[str]] = None

    @staticmethod
    def from_dict(d):
        return OptionsUnusualTrade(
            ticker=d.get("ticker"),
            underlying_ticker=d.get("underlying_ticker"),
            root=d.get("root"),
            sip_timestamp=d.get("sip_timestamp"),
            sequence_number=d.get("sequence_number"),
            price=d.get("price"),
            size=d.get("size"),
            exchange=d.get("exchange"),
            conditions=d.get("conditions"),
            flags=d.get("flags"),
        )


@modelclass
class OptionsAdminMessage:
    "An OPRA administrative message, such as a FLEX option print or an operational notice."

    id: Optional[str] = None
    timestamp: Optional[int] = None
    exchange: Optional[int] = None
    message: Optional[str] = None
    sequence_number: Optional[int] = None
    retransmission: Optional[bool] = None

    @staticmethod
    def from_dict(d):
        return OptionsAdminMessage(
            id=d.get("id"),
            timestamp=d.get("timestamp"),
            exchange=d.get("exchange"),
            message=d.get("message"),
            sequence_number=d.get("sequence_number"),
            retransmission=d.get("retransmission"),
        )


@modelclass
class OptionsFlexTrade:
    "A FLEX option trade parsed from OPRA administrative messages."

    adjusts_id: Optional[str] = None
    cancels_id: Optional[str] = None
    clearing_symbol: Optional[str] = None
    closing_price: Optional[float] = None
    contract_type: Optional[str] = None
    date: Optional[str] = None
    delta: Optional[float] = None
    dollar_strike_price: Optional[float] = None
    equity_leg_count: Optional[int] = None
    exchange: Optional[int] = None
    exercise_style: Optional[str] = None
    expiration_date: Optional[str] = None
    final_price: Optional[float] = None
    id: Optional[str] = None
    leg_count: Optional[int] = None
    leg_number: Optional[int] = None
    message: Optional[str] = None
    message_type: Optional[str] = None
    package_id: Optional[str] = None
    price: Optional[float] = None
    price_format: Optional[str] = None
    price_type: Optional[str] = None
    record_type: Optional[str] = None
    reference_price: Optional[float] = None
    retransmission: Optional[bool] = None
    sequence_number: Optional[int] = None
    settlement: Optional[str] = None
    size: Optional[int] = None
    standard_leg_count: Optional[int] = None
    strike_price: Optional[float] = None
    timestamp: Optional[int] = None
    underlying_ticker: Optional[str] = None

    @staticmethod
    def from_dict(d):
        return OptionsFlexTrade(
            adjusts_id=d.get("adjusts_id"),
            cancels_id=d.get("cancels_id"),
            clearing_symbol=d.get("clearing_symbol"),
            closing_price=d.get("closing_price"),
            contract_type=d.get("contract_type"),
            date=d.get("date"),
            delta=d.get("delta"),
            dollar_strike_price=d.get("dollar_strike_price"),
            equity_leg_count=d.get("equity_leg_count"),
            exchange=d.get("exchange"),
            exercise_style=d.get("exercise_style"),
            expiration_date=d.get("expiration_date"),
            final_price=d.get("final_price"),
            id=d.get("id"),
            leg_count=d.get("leg_count"),
            leg_number=d.get("leg_number"),
            message=d.get("message"),
            message_type=d.get("message_type"),
            package_id=d.get("package_id"),
            price=d.get("price"),
            price_format=d.get("price_format"),
            price_type=d.get("price_type"),
            record_type=d.get("record_type"),
            reference_price=d.get("reference_price"),
            retransmission=d.get("retransmission"),
            sequence_number=d.get("sequence_number"),
            settlement=d.get("settlement"),
            size=d.get("size"),
            standard_leg_count=d.get("standard_leg_count"),
            strike_price=d.get("strike_price"),
            timestamp=d.get("timestamp"),
            underlying_ticker=d.get("underlying_ticker"),
        )
