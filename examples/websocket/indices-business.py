from massive import WebSocketClient
from massive.websocket.models import WebSocketMessage, Feed, Market
from typing import List

# Indices business customers connect to each licensed feed separately.
# Use Feed.Business for real-time or Feed.DelayedBusiness for 15-minute delayed.
#
# Market.IndicesCboeMain         wss://business.massive.com/indices/cboe-main
# Market.IndicesCboeCGI          wss://business.massive.com/indices/cboe-cgi
# Market.IndicesCboeFTSE         wss://business.massive.com/indices/cboe-ftse
# Market.IndicesCboeMSCI         wss://business.massive.com/indices/cboe-msci
# Market.IndicesCboeCCCY         wss://business.massive.com/indices/cboe-cccy
# Market.IndicesCboeINAV         wss://business.massive.com/indices/cboe-inav
# Market.IndicesCboeMorningstar  wss://business.massive.com/indices/cboe-mstar
# Market.IndicesNasdaqGIDS       wss://business.massive.com/indices/nasdaq-gids
# Market.IndicesCMEDowJones      wss://business.massive.com/indices/cme-dow-jones

client = WebSocketClient(feed=Feed.Business, market=Market.IndicesCMEDowJones)

# Value
client.subscribe("V.I:DJI")  # Dow Jones Industrial Average
# client.subscribe("V.*")  # all tickers on this feed

# Aggregates (per minute)
# client.subscribe("AM.I:DJI")

# Aggregates (per second), real-time only
# client.subscribe("A.I:DJI")


def handle_msg(msgs: List[WebSocketMessage]):
    for m in msgs:
        print(m)


client.run(handle_msg)
