import pandas as pd
import json
import urllib
import os.path

start="2019-12-01"
end="2019-12-19"

# fixme: need to add chanel B
# channel A: "Label":"ROCIS_q3m3_I",
# channel B: "Label":"ROCIS_q3m3_I B",

df = pd.read_csv("input/purple_air_metadata_2019.csv")
df = df[['Unit name', 'DEVICE_LOCATIONTYPE', 'THINGSPEAK_PRIMARY_ID',
        'THINGSPEAK_PRIMARY_ID_READ_KEY', 'THINGSPEAK_SECONDARY_ID',
        'THINGSPEAK_SECONDARY_ID_READ_KEY']]
df = df[pd.notnull(df['THINGSPEAK_PRIMARY_ID'])]

df['urlstring_1'] = df.apply(lambda r:'https://api.thingspeak.com/channels/{:.0f}/feeds.json?api_key={}&start={}&end={}'.format(r['THINGSPEAK_PRIMARY_ID'], r['THINGSPEAK_PRIMARY_ID_READ_KEY'], start, end), axis=1)
df['urlstring_2'] = df.apply(lambda r:'https://api.thingspeak.com/channels/{:.0f}/feeds.json?api_key={}&start={}&end={}'.format(r['THINGSPEAK_SECONDARY_ID'], r['THINGSPEAK_SECONDARY_ID_READ_KEY'], start, end), axis=1)

output_folder = os.path.abspath(os.path.join(os.getcwd(), os.pardir)) + "/DataBySensor/PurpleAir/download_with_api/{}_{}/".format(start, end)

for i in (df.index):
    print(i)
    # primary
    urlstring = df['urlstring_1'][i]
    response = urllib.urlopen(urlstring)
    data = json.loads(response.read())
    dftemp = pd.DataFrame(data['feeds'])
    dftemp.to_csv("{}{}_primary_{}_{}.csv".format(output_folder, df['Unit name'][i],
    # secondary
    urlstring = df['urlstring_2'][i]
    response = urllib.urlopen(urlstring)
    data = json.loads(response.read())
    dftemp = pd.DataFrame(data['feeds'])
    dftemp.to_csv("{}{}_secondary_{}_{}.csv".format(output_folder, df['Unit name'][i],
                                                  start, end), index=False)
    print("finish")
