import streamlit as st
import pandas as pd
import plotly.express as px



#add a title to the web app
st.title("Simple Earthquake Piot")

#Read earthquake data from a csv file
eq =pd.read_csv("eq_mm.csv")

# add a subheader
st.subheader("Regional seismic Activity Map")

#Display an interactive map
st.map(
    data=eq,
    latitude='latitude',
    longitude='longitude',
    zoom=5,
    height=700
)


#create a bar chart /histrogram 
st.subheader("Count of Earthquakes by Magnitude")
mag_counts = eq['mag'].value_counts().sort_index()
st.bar_chart(mag_counts)


#create a scatter plot of magnitude vs depth
st.subheader("Magnitude vs Depth")
st.scatter_chart(
    data=eq,
    x='mag',
    y='depth'
)


#create a line chart of earthquake occurrences over time
st.subheader("Seismic Activity Timeline")
eq['time'] = pd.to_datetime(eq['time'])
st.line_chart(
    data=eq,
    x='time',
    y='mag'   
    
    )
#add side page layout
st.set_page_config(
    page_title="Myanmar Earthquake Info",
    layout="wide"
)

#add side bar
st.sidebar.title("About This App")
st.sidebar.info(
    """
    Myanmar Earthquake Info\n
    This dashboard provides insights into seismic activity in Myanmar from 1970 to 2025. It includes an interactive map, magnitude distribution, and depth analysis of earthquakes.\n
    * **Data Source:** USGS(United States Geological Survey) Earthquake Catalog\n
    * **Time Range:** 1970 - 2025\n
    * **Features:** interactive mapping with pop-up details, magnitude frequency analysis, and depth-intensity correlation.\n
    * **Created by:** Naing Lin Htun
    """
)

st.sidebar.markdown("-------")
st.sidebar.title("Data Visualization Project by Naing Lin Htun")


#add a title to the web app
st.title("Myanmar Earthquake Information Dashboard")

#Read earthquake data from a csv file
eq =pd.read_csv("eq_mm.csv")    

#Display an interactive map
st.subheader("Regional Seismic Activity Map")
# st.map( 
#     data=eq,
#     latitude='latitude',
#     longitude='longitude',
#     zoom=5,
#     height=700
# )


eq['size_viz']=eq['mag']** 3
fig = px.scatter_mapbox(
    eq,
    lat='latitude',
    lon='longitude',
    size='size_viz',
    color='mag',
    hover_name='place',
    hover_data={'mag': True, 'depth': True, 'time': True, 'size_viz': False},
    zoom=5,
    height=700,
    size_max=25,
    color_continuous_scale="Blues_r"
)

fig.update_coloraxes(colorbar_title="Magnitude")
#add a base map
fig.update_layout(mapbox_style="open-street-map")
fig.update_layout(margin={"r":0,"t":0,"l":0,"b":0})

st.plotly_chart(fig, use_container_width=True)











