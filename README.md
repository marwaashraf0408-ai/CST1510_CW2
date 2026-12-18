# CST1510 Data App

The CST1510 Data App is a Streamlit app I created to explore COVID-19 data from different countries. Users can register, log in, search and sort data, view charts, manage records and ask questions using the Ask AI feature.


**Data:** COVID-19 by country from disease.sh https://disease.sh/v3/covid-19/countries

## Run it

```
python -m pip install -r requirements.txt
python fetch_data.py        # get the data from the API
python load_data.py         # put it in the database
streamlit run main.py       # start the app
```

To use the Ask AI page, copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and put your key in it (never upload that file).

## What is in it

| File | Job |
|---|---|
| `fetch_data.py` | gets the data from the API |
| `load_data.py` | copies it into the database |
| `main.py`, `pages/` | the Streamlit app |
| `app_model/` | the code: database, users, data, login state, AI |

### Deployed app
https://cst1510cw2-di97xdbmfsvosb9d3nukx7.streamlit.app/Ask_AI