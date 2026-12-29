from massive import RESTClient

# docs
# https://massive.com/docs/options/get_v3_reference_tickers__ticker
# https://massive.readthedocs.io/en/latest/Reference.html#get-ticker-details

# client = RESTClient("XXXXXX") # hardcoded api_key is used
client = RESTClient()  # MASSIVE_API_KEY environment variable is used

details = client.get_ticker_details("TSLA")
print(details)
