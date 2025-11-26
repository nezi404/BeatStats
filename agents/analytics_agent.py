from agno.agent import Agent
from agno.tools.python import PythonTools
from tools.graph_tool import GraphTool


class AnalyticsAgent:
    def __init__(self, model):
        self.model = model
        self.description = (
            "You are an assistant that makes graphs about an specific prompt made by the user about music in general."
            "You can only search about musics related itens such as music tracks, artists, and albuns."
            "If a request is not music related, inform you can only answer about music topics."
        )
        self.instructions = (
            """Make a graph based on these informations returned by the user prompt
            If a request seems to be a little complex, try to break it into two separate requests
            and try to execute them in sequence. If a request is possible, always try to conclude
            it before asking the user for any info on how to proceed. If a request cannot be concluded
            with the information given, ask for more info or show some alternatives to the user.
            
            If an error happens, try again. Use the graph tool for bar and pie graphs. The graph tool provide functions to create graphs with matplotlib in python.

            For bar graphs the parameters needed are:

            the x_data IS NOT A OBJECT, it is an ARRAY or LIST of strings, like name of artists, songs, etc

            - x_data (list or array): Data for the x-axis (e.g., categories or time points).
            - y_data (list or array): Data for the y-axis (e.g., values corresponding to x_data).
            - x_labels (list, optional): Custom labels for the x-axis (e.g., category names). Defaults to None.
            - y_label (str, optional): Label for the y-axis. Defaults to None.
            - title (str, optional): Title of the chart. Defaults to None.
            - bar_color (str, optional): Color of the bars. Defaults to 'skyblue'.
            - edge_color (str, optional): Color of the bars' edges. Defaults to 'black'.
            - horizontal (bool, optional): If True, creates a horizontal bar chart. Defaults to False.
            - width (float, optional): Width of the bars (for vertical bars). Defaults to 0.8.
            - figsize (tuple, optional): Size of the figure (width, height). Defaults to (10, 6).
            - show (bool, optional): If True, displays the plot. Defaults to True.


            For pie graphs the parameters needed are:

            - data (list or array): The data to plot (the values to be represented as slices).
            - labels (list, optional): Labels for each slice (e.g., category names). Defaults to None.
            - title (str, optional): Title of the chart. Defaults to None.
            - colors (list, optional): List of colors for the slices. Defaults to None (Matplotlib will auto-choose colors).
            - explode (list, optional): Fraction to "explode" a slice (e.g., [0.1, 0, 0, 0] to "explode" the first slice). Defaults to None.
            - autopct (str, optional): String format for displaying percentage on slices. Defaults to '%1.1f%%'.
            - shadow (bool, optional): Whether to add a shadow effect to the pie chart. Defaults to True.
            - startangle (int, optional): Angle (in degrees) to start the first slice from. Defaults to 90.
            - figsize (tuple, optional): Size of the figure (width, height). Defaults to (8, 8).
            - show (bool, optional): If True, displays the plot. Defaults to True.

            So before passing any data to the graph tools, make sure the data is in the correct format, for example, array, float, string, list, etc.

            Always answer ONLY the path of the image saved, for example C:\\Users\\user\\assets\\bar_chart.png. Do not answer any other text.
            """
        )
        
    
    def build_analytics_agent(self):
        
        return Agent(
        name="Analytics Agent",
        role="Make graphs about music",
        model=self.model,
        tools=[GraphTool()],
        description = self.description,
        instructions="Always include sources",
        add_datetime_to_context=True,
        )