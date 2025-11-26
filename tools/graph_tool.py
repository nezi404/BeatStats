import os
from agno.tools import Toolkit
import matplotlib.pyplot as plt

class GraphTool(Toolkit):

    def __init__(self):
        super().__init__(
            name="graph_tool",
            tools=[
                self.bar_graph,
                self.pie_chart,
            ]
        )

    def bar_graph(self, x_data, y_data, x_labels=None, y_label=None, title=None, 
                     bar_color='skyblue', edge_color='black', horizontal=True, 
                     width=0.8, figsize=(10, 6), show=True):
        
        print("GRAFICO DE BARRAA", x_data)
        print("GRAFICO DE BARRAA2", y_data)

               
        fig, ax = plt.subplots(figsize=figsize)
        
        if horizontal:
            ax.barh(x_data, y_data, color=bar_color, edgecolor=edge_color)
        else:
            ax.bar(x_data, y_data, color=bar_color, edgecolor=edge_color, width=width)
        
        if x_labels:
            ax.set_xticklabels(x_labels)
        
        if y_label:
            ax.set_ylabel(y_label)
        
        if title:
            ax.set_title(title)
        
        ax.grid(True, axis='y', linestyle='--', alpha=0.7)

        plt.tight_layout()

        if not os.path.exists("assets"):
            os.makedirs("assets")

        image_path = os.path.join("assets", "bar_chart.png")
        fig.savefig(image_path)  # Save the image in the 'assets' folder
        print(f"Bar chart saved to {image_path}")

        img_url = os.getcwd() +"\\bar_chart.png"
        print(img_url)
        return img_url
    
    def pie_chart(self, data, labels=None, title=None, colors=None, explode=None, 
                     autopct='%1.1f%%', shadow=True, startangle=90, figsize=(8, 8), show=True):
              
        fig, ax = plt.subplots(figsize=figsize)
        
        wedges, texts, autotexts = ax.pie(
            data, 
            labels=labels, 
            colors=colors, 
            explode=explode, 
            autopct=autopct, 
            shadow=shadow, 
            startangle=startangle,
            wedgeprops={'edgecolor': 'black'}  
        )
        
        if title:
            ax.set_title(title)

        for autotext in autotexts:
            autotext.set(size=10, weight="bold", color="white")
        
        if show:
            plt.show()

        return fig, ax
