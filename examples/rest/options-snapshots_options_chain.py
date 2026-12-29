from massive import RESTClient

# docs
# https://massive.com/docs/options/get_v3_snapshot_options__underlyingasset
# https://massive.readthedocs.io/en/latest/Snapshot.html#get-all-snapshots

# client = RESTClient("XXXXXX") # hardcoded api_key is used
client = RESTClient()  # MASSIVE_API_KEY environment variable is used

options_chain = []
for o in client.list_snapshot_options_chain(
    "HCP",
    params={
        "expiration_date.gte": "2024-03-16",
        "strike_price.gte": 20,
    },
):
    options_chain.append(o)
print(options_chain)
