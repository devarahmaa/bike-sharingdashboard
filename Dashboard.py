import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

#Config page
st.set_page_config(page_title="Bike Sharing Dashboard", layout="wide")

#Load data
day_df=pd.read_csv("day.csv")
hour_df=pd.read_csv("hour.csv")

#Preprocessing
day_df["dteday"]=pd.to_datetime(day_df["dteday"])
hour_df["dteday"]=pd.to_datetime(hour_df["dteday"])

day_df["year"]=day_df["yr"].replace({0: 2011, 1:2012})
hour_df["year"]=hour_df["yr"].replace({0: 2011, 1:2012})
day_df["weathersit"]=day_df["weathersit"].replace({1:"Cerah", 2:"Berkabut", 3:"Salju/hujan", 4:"Hujan lebat"})

#Sidebar filter
st.sidebar.header("Filter Data")
selected_year=st.sidebar.multiselect("Pilih Tahun",
                                     options=day_df["year"].unique(),
                                     default=day_df["year"].unique())
selected_weather=st.sidebar.multiselect("Pilih Cuaca",
                                        options=day_df["weathersit"].unique(),
                                        default=day_df["weathersit"].unique())
selected_hour=st.sidebar.slider("Rentang jam", 0, 23, (0, 23))

#Filter data
filtered_day=day_df[(day_df["year"].isin(selected_year))& (day_df["weathersit"].isin(selected_weather))]
filtered_hour=hour_df[(hour_df["year"].isin(selected_year))&(hour_df["hr"]>=selected_hour[0])&(hour_df["hr"]<=selected_hour[1])]

if filtered_day.empty or filtered_hour.empty:
    st.warning("Data tidak tersedia untuk kombinasi filter yang Anda pilih. Silahkan ubah filter di sidebar.")
else:
    #Judul
    st.title("Bike Sharing Dashboard")
    st.markdown("Analisis interaktif penyewaan sepeda berdasarkan cuaca, waktu, dan pola penggunaan.")

    #Metrics
    col1, col2, col3=st.columns(3)
    col1.metric("Total Rental", int(filtered_day["cnt"].sum()))
    col2.metric("Rata-rata Harian", int(filtered_day["cnt"].mean()))
    col3.metric("Jumlah data", filtered_day.shape[0])

    #Visual cuaca
    st.subheader("Pengaruh Cuaca terhadap Penyewaan")
    weather_rentals=filtered_day.groupby("weathersit")["cnt"].mean().reset_index()
    fig1, ax1=plt.subplots()
    sns.barplot(x="weathersit", y="cnt", data=weather_rentals, ax=ax1)
    ax1.set_title("Rata-rata penyewaan terhadap Cuaca")
    ax1.set(xlabel="Kondisi Cuaca", ylabel="Rata-rata Jumlah Sewa")
    st.pyplot(fig1)

    fig2, ax2=plt.subplots(1, 3, figsize=(18, 5))
    sns.scatterplot(x="temp", y="cnt", data=filtered_day, ax=ax2[0])
    ax2[0].set_title("Suhu vs Penyewaan")
    ax2[0].set(xlabel="Temperature", ylabel="Total Jumlah Sewa")

    sns.scatterplot(x="hum", y="cnt", data=filtered_day, ax=ax2[1])
    ax2[1].set_title("Kelembapan vs Penyewaan")
    ax2[1].set(xlabel="Kelembapan", ylabel="Total Jumlah Sewa")

    sns.scatterplot(x="windspeed", y="cnt", data=filtered_day, ax=ax2[2])
    ax2[2].set_title("Kecepatan Angin vs Penyewaan")
    ax2[2].set(xlabel="Kecepatan Angin", ylabel="Total Jumlah Sewa")
    st.pyplot(fig2)

    #Heatmap Korelasi
    corr=filtered_day[["temp", "hum", "cnt"]].corr()
    fig3, ax3=plt.subplots()
    sns.heatmap(corr, annot=True, cmap="coolwarm", ax=ax3)
    st.pyplot(fig3)

    #visual pola jam dan hari kerja
    st.subheader("Penyewaan per Jam Hari Kerja vs Hari Libur")
    fig4_dist, ax4_dist = plt.subplots(figsize=(10, 5))
    data_plot = filtered_hour.groupby(['workingday', 'hr'])["cnt"].mean().reset_index()
    data_plot["workingday"] = data_plot["workingday"].map({0: "Libur", 1: "Hari Kerja"})
    sns.lineplot(data=data_plot, x='hr', y='cnt', hue='workingday', marker='o', ax=ax4_dist)
    ax4_dist.set_title("Distribusi Penyewaan Bike per Jam Hari Kerja vs Hari Libur")
    ax4_dist.set(xlabel="Jam", ylabel="Rata-rata Rental")
    ax4_dist.set_xticks(range(0, 24))
    ax4_dist.grid(True, alpha=0.3)
    st.pyplot(fig4_dist)

    #Total Perbandingan
    total_workingday=filtered_hour.groupby("workingday")["cnt"].sum().reset_index()
    total_workingday["workingday"]=total_workingday["workingday"].replace({
        0:"Libur",
        1:"Hari Kerja"})
    fig5, ax5=plt.subplots()
    sns.barplot(x="workingday", y="cnt", data=total_workingday, ax=ax5)
    col4, col5=st.columns(2)
    work=total_workingday[total_workingday["workingday"]=="Hari Kerja"]["cnt"].values[0]
    holiday=total_workingday[total_workingday["workingday"]=="Libur"]["cnt"].values[0]
    col4.metric("Total Hari Kerja", int(work))
    col5.metric("Total Hari Libur", int(holiday))

    #Visual clustering
    st.subheader("Clustering Tingkat Penyewaan")
    filtered_hour["rental_group"]=pd.cut(filtered_hour["cnt"],
                                     bins=[0, 100, 300, 600, filtered_hour["cnt"].max()],
                                     labels=["Rendah", "Sedang", "Tinggi", "Sangat Tinggi"])
    fig6, ax6=plt.subplots()
    sns.countplot(x="hr", hue="rental_group", data=filtered_hour, ax=ax6)
    ax6.set_title("Clustering Penyewaan Berdasarkan Jam")
    ax6.set(xlabel="Jam", ylabel="Total Jumlah Sewa")
    st.pyplot(fig6)

    #insight
    st.subheader("Insight Otomatis")
    top_weather=weather_rentals.sort_values(by="cnt", ascending=False).iloc[0]
    low_weather=weather_rentals.sort_values(by="cnt", ascending=True).iloc[0]
    peak_hour = data_plot.sort_values(by="cnt", ascending=False).iloc[0]["hr"]

    st.write(f"Penyewaan tertinggi saat cuaca **{top_weather['weathersit']}**.")
    st.write(f"Penyewaan terendah saat cuaca **{low_weather['weathersit']}**.")
    st.write(f"Jam paling sibuk adalah sekitar pukul **{int(peak_hour)}:00**.")