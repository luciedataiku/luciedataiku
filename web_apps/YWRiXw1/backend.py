#import dash_html_components as html

# build your Dash app
#app.layout = html.Div()

import dataiku
import dash
from dash import dcc
import dash_bootstrap_components as dbc
from dash import html, callback_context
from dash.dependencies import Input, Output, State, MATCH, ALL
from dash import dash_table
import pandas as pd
import numpy as np
import dataikuapi
#import generalized_linear_models
#sys.modules['generalized_linear_models'] = generalized_linear_models

app.config.external_stylesheets = [dbc.themes.BOOTSTRAP]
#use_api = dataiku.get_custom_variables()["use_api"]
#api_node_url = dataiku.get_custom_variables()["api_node_url"]

use_api = "False"


#if use_api == "True":
#    client = dataikuapi.APINodeClient(api_node_url, "claim_risk")
#else:
high_revenue = dataiku.Model("2hfV29H6")
high_revenue_predictor = high_revenue.get_predictor()
#claim_severity = dataiku.Model("j1Mpq3TM")
#claim_severity_predictor = claim_severity.get_predictor()
#pure_premium = dataiku.Model("PVKl9xt0")
#pure_premium_predictor = pure_premium.get_predictor()

def process_data(data):
    data = pd.DataFrame.from_dict(data={k: [data[k]] for k in data})
#    data['VehAge'] = data['VehAge'].clip(upper=20)
#    data['DrivAge'] = data['DrivAge'].clip(lower=20, upper=90)
#    data['VehPower'] = data['VehPower'].clip(upper=9).astype(str)
#    data['VehAgeBin'] = pd.cut(data['VehAge'], bins=[0, 1, 10, 100], right=False, labels=['0 : 1', '1 : 10', '10 : 100'])
#    data['DrivAgeBin'] = pd.cut(data['DrivAge'],  bins=[20, 21, 26, 31, 41, 51, 71, 100], right=False,
#                                labels=['20 : 21', '21 : 26', '26 : 31', '31 : 41', '41 : 51', '51 : 71', '71 : 100'])
#    data['LogDensity'] = np.log10(data['Density'])
#    data['LogDensityBin'] = pd.cut(data['LogDensity'], right=False, bins=list(range(6)), labels=[str(i) for i in range(5)])
#    data['BonusMalus'] = data['BonusMalus'].clip(upper=150)
#    data['LogBonusMalus'] = np.log10(data['BonusMalus'])
#    BonusMalusBins = list(range(50, 160, 10))
#    data['BonusMalusBin'] = pd.cut(data['BonusMalus'], right=False, bins=BonusMalusBins, labels=[str(i) for i in BonusMalusBins[:-1]])
    return data

def make_prediction(predictor, data):
    prediction = predictor.predict(data)
    return prediction

def slider(min_value, max_value, step, marks, default, slider_id, title, description):
    return dbc.Row([dbc.Col([html.H6(title, style={'margin-bottom': '0em'}), 
                             html.P(description, style={'color': '#8f8f8f', 'font-size': '12px'})], md=6), 
                    dbc.Col(dcc.Slider(min_value,
                     max_value,
                     step,
                     marks=marks,
                     value=default,
                     id=slider_id,
    tooltip={"placement": "bottom", "always_visible": True}), md=6)], style={'margin-bottom': '0em'})    

def dropdown(options, default, dropdown_id, title, description):
    return dbc.Row([dbc.Col([html.H6(title, style={'margin-bottom': '0em'}), 
                             html.P(description, style={'color': '#8f8f8f', 'font-size': '12px'})], md=6),
                    dbc.Col(dcc.Dropdown(id=dropdown_id,
                       options=[{'label': value, 
                                 'value': value}
                         for value in options],
                       value=default), md=6, style={'font-size': '12px'})], 
                   style={'margin-bottom': '0em'})

gdp_slider = slider(8, 100889, 1,
                                   marks={'8': 8,
                     '100889': 100889},
               default=38666,
               slider_id='gdp',
              title='GDP per Capita',
              description='GDP per capita')

price_slider = slider(10, 118, 1,
                                 marks={'10': 10,
                     '118': 118},
               default=42,
               slider_id='price',
              title='Price First Item Purchased',
           description='The price of the item when it was first purchased')

age_slider = slider(18, 99, 1,
                               marks={'18': 18,
                     '30': 30,
                     '60': 60,
                     '99': 99},
               default=42,
               slider_id='age',
              title='Age',
              description='Customer\'s age, in years')

pages_visited_slider = slider(1, 14, 1,
               marks={'1': 1,
                     '6': 6,
                     '14': 14},
               default=6,
               slider_id='pages-visited',
               title='Pages Visited',
               description='The number of pages visisted on the website')

country_dropdown = dropdown(
                    ['Algeria', 'Angola', 'Argentina', 'Armenia', 'Aruba', 'Australia', 'Austria', 'Bahrain', 'Bangladesh', 'Belarus', 'Belgium', 'Bolivia', 'Bosnia and Herzegovina', 'Botswana', 'Brazil', 'Bulgaria', 'Canada', 'Chile', 'China', 'Colombia', 'Costa Rica', 'Croatia', 'Cyprus', 'Denmark', 'Djibouti', 'Dominican Republic', 'Ecuador', 'Egypt', 'El Salvador', 'Estonia', 'Finland', 'France', 'Georgia', 'Germany', 'Greece', 'Guatemala', 'Guyana', 'Honduras', 'Hong Kong', 'Hungary', 'Iceland', 'India', 'Indonesia', 'Iran', 'Ireland', 'Israel', 'Italy', 'Japan', 'Jordan', 'Kazakhstan', 'Kenya', 'Kuwait', 'Latvia', 'Lebanon', 'Liberia', 'Libya', 'Lithuania', 'Luxembourg', 'Malaysia', 'Maldives', 'Malta', 'Mauritius', 'Mexico', 'Moldova', 'Montenegro', 'Morocco', 'Mozambique', 'Nepal', 'Netherlands', 'New Zealand', 'Nigeria', 'Norway', 'Oman', 'Pakistan', 'Panama', 'Paraguay', 'Peru', 'Philippines', 'Poland', 'Portugal', 'Qatar', 'Romania', 'Russia', 'Rwanda', 'Samoa', 'Saudi Arabia', 'Senegal', 'Serbia', 'Seychelles', 'Singapore', 'Slovakia', 'Slovenia', 'South Africa', 'South Korea', 'Spain', 'Suriname', 'Sweden', 'Switzerland', 'Taiwan', 'Tanzania', 'Thailand', 'Trinidad and Tobago', 'Tunisia', 'Turkey', 'Ukraine', 'United Arab Emirates', 'United Kingdom', 'United States', 'Uruguay', 'Venezuela', 'Vietnam', 'Yemen'],
                    default='United States',
                    dropdown_id='country',
                    title='Country',
                    description='Country where customer is located, based on IP')

campaign_dropdown = dropdown(
                        ['true', 'false'],
                    default='true',
                    dropdown_id='campaign',
                    title='Campaign',
                    description='Has the customer responded to a campaign previously?')


density_slider = slider(0, 27000, 1,
               marks={'100': 100,
                     '1000': 1000,
                     '10000': 10000},
               default=100,
               slider_id='density',
              title='Density',
              description='population density of the city the customer lives in, in number of inhabitants per square-kilometer')

gender_dropdown = dropdown(
                        ['F', 'M'],
                    default='F',
                    dropdown_id='gender',
                    title='Gender',
                    description='Gender of the customer')

def render_prediction(name, value):
    return dbc.Row([
            dbc.Col(html.H6(name + ": ", style={'text-align': 'left'}), md=6),
            dbc.Col(html.H6(str(value), 
                    style={'margin-bottom': '2em', 'text-align': 'left', 'color': '#3b99fc'}), md=6)])

@app.callback(Output('result', 'children'),
              Input('gdp', 'value'),
              Input('price', 'value'),
              Input('age', 'value'),
              Input('pages-visited', 'value'),
              Input('country', 'value'),
              Input('campaign', 'value'),
              Input('gender', 'value'))

def render_results(gdp, price,
                  age, pages_visited,
                  country, campaign,
                  gender):
    if use_api == "True":
        record_to_predict = {
            #"Exposure": "1",
            #"ClaimNb": "1",
            "GDP_per_cap": str(gdp),
            "price_first_item_purchased": str(price),
            "age": str(age),
            "pages_visited": str(pages_visited),
            "Country": str(country),
            "campaign": str(campaign),
            "gender": str(gender)
        }
        high_revenue = client.predict_record("high_revenue", record_to_predict)['result']['prediction']
#        claim_severity = client.predict_record("claim_severity", record_to_predict)['result']['prediction']
#        pure_premium = client.predict_record("pure_premium", record_to_predict)['result']['prediction']
    else:
        record_to_predict = {
            #"Exposure": 1,
            #"ClaimNb": 1,
            "GDP_per_cap": gdp,
            "price_first_item_purchased": price,
            "age": age,
            "pages_visited": pages_visited,
            "Country": country,
            "campaign": campaign,
            "gender": gender
        }
        processed_data = process_data(record_to_predict)
        print('----------Processed Data----------')
        print(processed_data)
        high_revenue = make_prediction(high_revenue_predictor, processed_data)['prediction'].iloc[0]
        #claim_severity = make_prediction(claim_severity_predictor, processed_data)['prediction'].iloc[0]
        #pure_premium = make_prediction(pure_premium_predictor, processed_data)['prediction'].iloc[0]
    output = dbc.Col([
        render_prediction('High Revenue Prediction', high_revenue)])
#        render_prediction('Claim Amount Prediction', claim_severity),
#        render_prediction('Compound Pure Premium Prediction', claim_frequency*claim_severity),
#        render_prediction('Tweedie Pure Premium Prediction', pure_premium)])
    return output

# build your Dash app
app.layout = dbc.Container(
    dbc.Col([
        html.H3("CLV Modeling App", style={'margin-bottom': '0em'}),
        html.P("On this interactive screen, the user can modify the input parameters of the model and check how they react. "+
               #"The compound model and the tweedie model are compared side by side. " + 
               "The model is called directly from the model deployed on the flow.",
              style={'color': '#8f8f8f', 'font-size': '14px', 'margin-top': '0em'}),
        html.Hr(),
        dbc.Row([
            dbc.Col([country_dropdown,
                    gdp_slider,
                    price_slider,
                    campaign_dropdown,
                    age_slider,
                    pages_visited_slider,
                    gender_dropdown], md=6,
                   style={'border-right': '1px solid',
                         'border-right-color': '#e3e4e4'}),
            dbc.Col([dbc.Container(id='result'),
                   html.Div([html.H6("Explanation", style={'font-size': '15px'}),
                             html.P("For this prediction, the model features are the ones set on the left-hand side. " + 
                                    "Whether a customer that matches the definition on the left would be targeted " +
                                    "as a high revenue customer is predicted using the High Revenue model.", 
                                    style={'font-size': '12px'})], 
                            style={'display': 'block', 
                                   'background': '#e6eef2',
                                    'padding': '20px',
                                    'border-radius': '5px',
                                    'color': '#31708f'})])
        ])
    ]), style={'font-family': 'Helvetica Neue'}
)

