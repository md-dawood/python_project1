from dash import Dash, html, dcc, Input, Output
import plotly.express as px

# Step 1: Load dataset
df = px.data.iris()

# Step 2: Create Dash application
app = Dash(__name__)

# Step 3: Define layout
app.layout = html.Div([

    html.H1("Iris Flower Analysis Dashboard"),

    html.Label("Select Flower Species"),

    dcc.Dropdown(
        id="species_dropdown",
        options=[
            {"label": species, "value": species}
            for species in df["species"].unique()
        ],
        value=df["species"].unique()[0],
        clearable=False
    ),

    dcc.Graph(id="iris_graph")

])


# Step 4: Create callback
@app.callback(
    Output("iris_graph", "figure"),
    Input("species_dropdown", "value")
)

def update_graph(selected_species):

    # Filter dataset
    filtered_df = df[
        df["species"] == selected_species
    ]

    # Generate graph
    fig = px.scatter(
        filtered_df,
        x="sepal_length",
        y="petal_length",
        color="species",
        size="petal_width",
        hover_data=["sepal_width"],
        title=f"Iris Flower Analysis - {selected_species}",
        labels={
            "sepal_length": "Sepal Length",
            "petal_length": "Petal Length",
            "species": "Flower Species"
        }
    )

    return fig


# Step 5: Run application
if __name__ == "__main__":
    app.run(debug=True)