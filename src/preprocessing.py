import pandas as pd


def load_data(filepath):
    """
    Load a CSV dataset.
    """
    return pd.read_csv(filepath)


def prepare_features(df):
    """
    Prepare features and target variables for modelling.
    """

    feature_columns = [
        "ProjectType",
        "Region",
        "Budget",
        "PlannedDuration",
        "ContractorExperience",
        "WeatherRisk",
        "MaterialInflation",
        "LabourAvailability",
        "SiteComplexity",
        "ClientChanges",
        "PermitsDelay",
        "SupplierDistance",
        "SafetyIncidentsHistory",
        "BudgetPerDay",
        "InflationImpact",
        "SupplierRisk",
        "ClientRisk",
        "ContractorRisk",
        "ComplexityScore"
    ]

    X = df[feature_columns]

    y_delay = df["Delay"]

    y_cost = df["CostOverrun"]

    return X, y_delay, y_cost