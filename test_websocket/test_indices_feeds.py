import json
import unittest
from massive import WebSocketClient
from massive.websocket import logger
from massive.websocket.models import (
    parse,
    EquityAgg,
    Feed,
    IndexValue,
    Market,
)

# frames captured verbatim from wss://business.massive.com/indices/cme-dow-jones
VALUE_FRAME = '[{"ev":"V","val":50691.66,"T":"I:DJI","t":1796834366004}]'
AGG_FRAME = '[{"ev":"A","sym":"I:DJI","o":50690.53,"c":50690.53,"h":50690.53,"l":50690.53,"s":1796834363000,"e":1796834364000}]'

FEED_PATHS = {
    Market.IndicesCboeMain: "indices/cboe-main",
    Market.IndicesCboeCGI: "indices/cboe-cgi",
    Market.IndicesCboeFTSE: "indices/cboe-ftse",
    Market.IndicesCboeMSCI: "indices/cboe-msci",
    Market.IndicesCboeCCCY: "indices/cboe-cccy",
    Market.IndicesCboeINAV: "indices/cboe-inav",
    Market.IndicesCboeMorningstar: "indices/cboe-mstar",
    Market.IndicesNasdaqGIDS: "indices/nasdaq-gids",
    Market.IndicesCMEDowJones: "indices/cme-dow-jones",
}


class IndicesFeedsTest(unittest.TestCase):
    def test_url(self):
        for market, path in FEED_PATHS.items():
            for feed, host in [
                (Feed.Business, "business.massive.com"),
                (Feed.DelayedBusiness, "delayed-business.massive.com"),
            ]:
                with self.subTest(market=market, feed=feed):
                    c = WebSocketClient(api_key="key", feed=feed, market=market)
                    self.assertEqual(c.url, f"wss://{host}/{path}")

    def test_market_from_str(self):
        for market, path in FEED_PATHS.items():
            with self.subTest(market=market):
                c = WebSocketClient(api_key="key", feed=Feed.Business, market=path)
                self.assertEqual(c.market, market)

    def test_parse(self):
        for market in FEED_PATHS:
            with self.subTest(market=market):
                self.assertEqual(
                    parse(json.loads(VALUE_FRAME), logger, market),
                    [
                        IndexValue(
                            event_type="V",
                            value=50691.66,
                            ticker="I:DJI",
                            timestamp=1796834366004,
                        )
                    ],
                )
                self.assertEqual(
                    parse(json.loads(AGG_FRAME), logger, market),
                    [
                        EquityAgg(
                            event_type="A",
                            symbol="I:DJI",
                            open=50690.53,
                            close=50690.53,
                            high=50690.53,
                            low=50690.53,
                            start_timestamp=1796834363000,
                            end_timestamp=1796834364000,
                        )
                    ],
                )
