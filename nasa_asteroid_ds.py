
import pandas as pd
import matplotlib.pyplot as plt
from scipy import  stats



'''This program gets A .csv file Report that contain index on asteroids. 
In this program I made function that will process this information to get a better understanding of the Data
There was use in Pandas, matplotlib, and scipy in this project'''



# This function is loading the file from known place and know file name AKA "nasa.csv"

def load_data():
    try:
        df = pd.read_csv("nasa.csv",sep = ',')
        return df
    except FileExistsError as e:
        print(e)

    except FileNotFoundError as e:
        print(e)
    except Exception as e:
        print(e)


# This function filtering all the steroids that were the closest approach
# to earth was in or later the year 2000

def mask_data(df):

    df["Close Approach Date"] = pd.to_datetime(df["Close Approach Date"])
    updated_data_graf = df[ df["Close Approach Date"].dt.year >= 2000]
    return updated_data_graf



# This function get all the raw table and remove from it the unnecessary
# column "Orbiting Body", "Neo Reference ID","Equinox".
# And in the end return the size of the table and columns names

def data_details( df ):

    df = df.drop(columns=["Orbiting Body", "Neo Reference ID","Equinox"])

    return df.shape[1], df.shape[0], list(df.columns)


# This function return the asteroids with the highest maximum Absolute Magnitude

def max_absolute_magnitude ( df ):

    max_dis = df["Absolute Magnitude"].idxmax()

    return (df.at[max_dis, "Name"], df.at[max_dis, "Absolute Magnitude"])


# This function return the minimum distance between the asteroid and the earth.
# At Close Approach event the distance is in KM

def closest_to_earth( df ):

    min_dis = df["Miss Dist.(kilometers)"].idxmin()
    return (df.at[min_dis, "Name"], df.at[min_dis, "Miss Dist.(kilometers)"])


# This function return the orbit ID that have the most asteroids init

def common_orbit( df ):

    return df["Orbit ID"].value_counts().sort_index().to_dict()


# This function return all the asteroids with minimal diameter that is
# larger than the average minimal diameter of the asteroids in the table.

def min_max_diameter( df ):

    avg = df["Est Dia in KM(max)"].mean()
    dp = df[df["Est Dia in KM(max)"] > avg]

    return len(dp)


# This function make histogram that shows the distribution over 100 bins of the average diameter of asteroids

def plt_hist_diameter( df ):
    avg = df[["Est Dia in KM(max)","Est Dia in KM(min)"]].mean(axis= 1)
    plt.hist(avg,100, color='blue',  edgecolor="black")
    plt.show()


# This function make histogram that shows the distribution of asteroids by amount. and by
# Their Minimum Orbit Intersection parameter

def plt_hist_common_orbit( df ):
    plt.hist(df[["Minimum Orbit Intersection"]], 10,color="blue", edgecolor="black")
    plt.show()


# This function make pie graph tha shows the presage of dangers astrides in the tabel and non-dangers.

def plt_pie_hazard( df ):
    haz = [len (df[df["Hazardous"] == True]),  len( df[df["Hazardous"] == False])]
    labels = ["hazard", "non-hazard"]
    col = ["blue", "red"]
    plt.pie(haz, labels= labels, colors= col,autopct= "%1.1f%%")
    plt.show()


# This function make liner regression between Miss Dist.(kilometers) to Miles per hour.
# Note: According to the table there is linear correction because the statement p_value < 0.05 is True

def plt_linear_motion_magnitude( df ):
    mds = df["Miss Dist.(kilometers)"]
    mph = df["Miles per hour"]

    a,b,r_value,p_value,std_err = stats.linregress(mds,mph)

    if p_value < 0.05:
        plt.scatter(mds,mph)
        plt.plot(mds, a*mds + b,color= "red")
        plt.show()


