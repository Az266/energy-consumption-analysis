import pandas as pd
import matplotlib.pyplot as plt

class EnergyAnalysis:

    def __init__(self):
        self.df = pd.read_csv("../data/LCL-June2015v2_99.csv")
        print("Dataset has successfully loaded")
        print("Dataset size:", len(self.df))

    def explore_data(self, df):

        # the first five records
        print("\n--- DATA EXPLORATION ---")
        print(df.head())

        #  the column names
        print("\nThe column names:")
        print(df.columns)

        # the number of rows and columns
        print("\nDataset size:")
        print(df.shape)

        #  data types and structure
        print("\nDataset info:")
        df.info()

    def clean(self, df):

        print("\n cleaning the datset")

        # the original number of records
        before = len(df)

        # Remove unnecessary spaces from column names
        df.columns = df.columns.str.strip()

        # Rename columns to make them easier to understand
        df = df.rename(columns={
            "LCLid": "household_id","stdorToU": "tariff",
            "DateTime": "datetime",
            "KWH/hh (per half hour)": "energy_kwh"
        })

        # Convert from strings into datetime and invalid readings are converted into NaN.
        df["datetime"] = pd.to_datetime(df["datetime"], errors="coerce")

        # Convert electricity readings into nums and invalid readings are converted into NaN.
        df["energy_kwh"] = pd.to_numeric( df["energy_kwh"], errors="coerce")

        print("\nUpdated data types:")
        print(df.dtypes)

        # Identify missing values in each column
        print("\nMissing values:")
        print(df.isnull().sum())

        print("\nAmount of missing energy records:")
        print(df[df["energy_kwh"].isnull()])
        df = df.dropna(subset=["energy_kwh", "datetime"])
        print("\nDuplicate repeated household and time:")
        print(df.duplicated(  subset=["household_id", "datetime"]).sum())
        print(df[df.duplicated(subset=["household_id", "datetime"], keep=False)].sort_values(["household_id", "datetime"]).head(20))
        # Count exact dupliates across all columns
        print("\n duplicates shown below:")
        print(df.duplicated().sum()) 
        df = df.drop_duplicates()# Remove identical records to prevent

        # Check for invalid negative electricity readings
        print("\nNegative readings:")
        print((df["energy_kwh"] < 0).sum())

        # Sort records by household and chronological order
        df = df.sort_values(["household_id", "datetime"])
        #  how many records were removed
        print("\ Total Data removed:", before - len(df))

        # Return the cleaned DataFrame
        return df

    def validate_data(self, df):
        print("\n--------- DATA VALIDATION -----")

        # Check for missing values
        if df.isnull().sum().sum() == 0:
            print("Confirmed: No missing values")
        else:
            print("There are missing values")

        # Check for duplicates
        if df.duplicated().sum() == 0:
            print("Confirmed: No exact duplicates")
        else:
            print("There are exact duplicates")

        if df.duplicated(subset=["household_id", "datetime"]).sum() == 0:
            print("Confirmed: No duplicate household ")
        else:
            print("There are duplicate household ")

        # Summary of the cleaned dataset
        print("\nNumber of rows:", len(df))
        print("Number of households:", df["household_id"].nunique())

        print("\nEarliest electricity reading:", df["datetime"].min())
        print("Latest electricity reading:", df["datetime"].max())

        print("\nReadings per household:")
        print(df["household_id"].value_counts())

        print("\nEnergy consumption statistics:")
        print(df["energy_kwh"].describe())

    def analyse_consumption(self, df):
        ## total energy used by all houshold 
        total_energy= df["energy_kwh"].sum()
        print("Total electricity consumption (kWh):", total_energy)
        # avageare enegery 
        average_energy = df["energy_kwh"].mean()

        ## avaergae enegry consumpting per household
        avaergae_perhouse= df.groupby("household_id")["energy_kwh"].mean()
        print(avaergae_perhouse)
        

        households_ordered = avaergae_perhouse.sort_values(ascending=False) 
        print(households_ordered)

    
    
    def analyse_time_of_day(self, df):
        """Analyse electricity consumption patterns throughout the day."""
        ## here weell use the datatime and the engy and hosuuhold id to see see when hosuhels use the most eneger and at what time


        print("\n--- TIME OF DAY ANALYSIS ---")

        # Extract time of day
        df["time"] = df["datetime"].dt.strftime("%H:%M")
        print(df[["time", "datetime"]].head())

        ## unieuiq timeslow where enery is high 
        print(df["time"].unique())
        average_per_time = df.groupby("time")["energy_kwh"].mean()

        print(average_per_time)

       # Identify peak consumption 
        highest_time = average_per_time.idxmax()
        print("Highest consumption time:", highest_time)

        lowest_time = average_per_time.idxmin()
        print("Lowest consumption time:", lowest_time)

        # Identify highest and lowest energy consumption
        highest_energy = average_per_time.max()
        print("Highest average energy (kWh):", highest_energy)

        lowest_energy = average_per_time.min()
        print("Lowest average energy (kWh):", lowest_energy)
    
    def analyse_day_of_week(self, df):
        df["specfic_day"] = df["datetime"].dt.day_name()#
        print(df[["datetime", "specfic_day"]].head())

        ## energy for each day 
        average_energyper_day = df.groupby("specfic_day")["energy_kwh"].mean()
        print(average_energyper_day)

         # Identify peak consumption periods
        highest_day = average_energyper_day.idxmax()
        print("Highest day energy :", highest_day)

        lowest_day=average_energyper_day.idxmin()
        print("lowest day energy :", lowest_day)

        highest_avg = average_energyper_day.max()
        print("Highest average energy (kWh):", highest_avg)

        lowest_avg=average_energyper_day.min()
        print("Lowest average energy (kWh):", lowest_avg)

    def monthyly(self,df):
        df["month"] = df["datetime"].dt.month_name()
        print(df[["datetime", "month"]].head())

        average_energyper_month = df.groupby("month")["energy_kwh"].mean()
        print(average_energyper_month)

        # Identify peak consumption 
        highest_month = average_energyper_month.idxmax()
        print("Highest month energy :", highest_month)

        lowest_month=average_energyper_month.idxmin()
        print("lowest month energy :", lowest_month)
        highest_avg_permonth = average_energyper_month.max()
        print("Highest average energy (kWh):", highest_avg_permonth)

        lowest_avg_permonth=average_energyper_month.min()
        print("Lowest average energy (kWh):", lowest_avg_permonth)

##  removing outlier 
        Q1 = df["energy_kwh"].quantile(0.25)
        Q3 = df["energy_kwh"].quantile(0.75)

        IQR = Q3 - Q1
        print("First quartile:", Q1)
        print("Third quartile:", Q3)
        print("Interquartile range:", IQR)

        lower_energy_limit = Q1 - (1.5 * IQR)
        upper_energy_limit = Q3 + (1.5 * IQR)

        print("Lower energy limit:", round(lower_energy_limit, 4))
        print("Upper energy limit:", round(upper_energy_limit, 4))

        unusually_high_energy_readings = df[ df["energy_kwh"] > upper_energy_limit ]

        print("Number of unusually high energy readings:", len(unusually_high_energy_readings))
    
    def diagrams(self,df):
        df["specific_day"] = df["datetime"].dt.day_name()

        average_energy_per_day = df.groupby("specific_day")["energy_kwh"].mean()
        days = ["Monday", "Tuesday", "Wednesday", "Thursday","Friday", "Saturday", "Sunday"]

        average_energy_per_day = average_energy_per_day.reindex(days)

        plt.bar(average_energy_per_day.index, average_energy_per_day.values)

        plt.title("Average Electricity Consumption by Day")
        plt.xlabel("Day")
        plt.ylabel("Average Energy per Half-Hour (kWh)")
        plt.xticks(rotation=70)
        plt.tight_layout()
        plt.savefig("../images/weekly_energy.png")
        plt.show()

        df["time"] = df["datetime"].dt.strftime("%H:%M")
        average_energy_per_time = df.groupby("time")["energy_kwh"].mean()
        plt.figure(figsize=(12, 6))
        plt.plot(average_energy_per_time.index, average_energy_per_time.values)
        plt.title("Average Electricity Consumption via Time of Day")
        plt.xlabel("Time of Day")
        plt.ylabel("Average Energy per Half-Hour (kWh)")
        plt.xticks(average_energy_per_time.index[::4], rotation=50)
        plt.tight_layout()
        plt.savefig("../images/hourly_energy.png")
        plt.show()


        df["month"] = df["datetime"].dt.month_name()
        average_energy_per_month = df.groupby("month")["energy_kwh"].mean()
        months = ["January", "February", "March", "April","May", "June", "July", "August",  "September", "October", "November", "December"]
        average_energy_per_month = average_energy_per_month.reindex(months)
        plt.figure(figsize=(10, 7))
        plt.plot(average_energy_per_month.index,average_energy_per_month.values, marker="o")
        plt.title("Average Monthly Electricity Consumption")
        plt.xlabel("Month")
        plt.ylabel("Average Energy per Half-Hour (kWh)")
        plt.xticks(rotation=50)
        plt.tight_layout()
        plt.savefig("../images/monthly_energy.png")
        plt.show()

        #consumption box plot

        plt.figure(figsize=(10, 7))

        plt.boxplot(df["energy_kwh"])

        plt.title("Outliers and Electricity Consumption")
        plt.ylabel("Energy (kWh)")

        plt.tight_layout()
        plt.savefig("../images/energy_outliers.png")
        plt.show()
if __name__ == "__main__":

    analysis = EnergyAnalysis()
    analysis.explore_data(analysis.df)
    analysis.df = analysis.clean(analysis.df)
    analysis.validate_data(analysis.df)
    analysis.analyse_consumption(analysis.df)
    analysis.analyse_time_of_day(analysis.df)
    analysis.analyse_day_of_week(analysis.df)
    analysis.monthyly(analysis.df)
    analysis.diagrams(analysis.df)

