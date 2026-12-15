import tkinter as tk
from tkinter import filedialog, messagebox, StringVar, OptionMenu, Frame
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import statsmodels.api as sm
from sklearn.preprocessing import StandardScaler

# Global DataFrame
df = None

# Function to load the dataset
def load_dataset():
    global df
    file_path = filedialog.askopenfilename(filetypes=[("CSV files", "*.csv"), ("All files", "*.*")])
    if file_path:
        df = pd.read_csv(file_path)
        messagebox.showinfo("Dataset Loaded", f"Dataset Loaded Successfully with {df.shape[0]} rows and {df.shape[1]} columns")
        update_column_options()

# Function to update dropdown options based on loaded dataset
def update_column_options():
    if df is not None:
        columns = df.columns.tolist()
        column_var.set(columns[0])  # Set default to the first column
        x_column_var.set(columns[1])  # Set default x-axis to the second column
        column_dropdown['menu'].delete(0, 'end')
        x_column_dropdown['menu'].delete(0, 'end')
        for col in columns:
            column_dropdown['menu'].add_command(label=col, command=tk._setit(column_var, col))
            x_column_dropdown['menu'].add_command(label=col, command=tk._setit(x_column_var, col))

# Function to display a scatter plot
def scatter_plot():
    if df is not None:
        x_col = x_column_var.get()
        y_col = column_var.get()
        plt.figure(figsize=(10, 6))
        sns.scatterplot(data=df, x=x_col, y=y_col, color='purple', s=100, edgecolor='black')
        plt.title(f"Scatter Plot: {y_col} vs {x_col}", fontsize=16, fontweight='bold')
        plt.xlabel(x_col, fontsize=12)
        plt.ylabel(y_col, fontsize=12)
        plt.grid(True)
        plt.show()
    else:
        messagebox.showwarning("Warning", "Please load a dataset first")

# Function to display a histogram
def histogram():
    if df is not None:
        plt.figure(figsize=(10, 6))
        df[column_var.get()].plot(kind='hist', bins=20, color='skyblue', edgecolor='black')
        plt.title(f"Histogram of {column_var.get()}", fontsize=16, fontweight='bold')
        plt.xlabel(column_var.get(), fontsize=12)
        plt.ylabel("Frequency", fontsize=12)
        plt.grid(True)
        plt.show()
    else:
        messagebox.showwarning("Warning", "Please load a dataset first")

# Function to display a line plot
def line_plot():
    if df is not None:
        x_col = x_column_var.get()
        y_col = column_var.get()
        plt.figure(figsize=(10, 6))
        sns.lineplot(data=df, x=x_col, y=y_col, marker='o', color='blue')
        plt.title(f"Line Plot: {y_col} vs {x_col}", fontsize=16, fontweight='bold')
        plt.xlabel(x_col, fontsize=12)
        plt.ylabel(y_col, fontsize=12)
        plt.grid(True)
        plt.show()
    else:
        messagebox.showwarning("Warning", "Please load a dataset first")

# Function to display a box plot
def box_plot():
    if df is not None:
        plt.figure(figsize=(10, 6))
        sns.boxplot(data=df, y=column_var.get(), x=x_column_var.get(), palette='Set2')
        plt.title(f"Box Plot of {column_var.get()}", fontsize=16, fontweight='bold')
        plt.xlabel(x_column_var.get(), fontsize=12)
        plt.ylabel(column_var.get(), fontsize=12)
        plt.grid(True)
        plt.show()
    else:
        messagebox.showwarning("Warning", "Please load a dataset first")

# Function to display data summary
def data_summary():
    if df is not None:
        summary = df.describe().transpose()
        summary_window = tk.Toplevel(root)
        summary_window.title("Data Summary")
        summary_window.geometry("600x400")
        summary_frame = Frame(summary_window)
        summary_frame.pack(fill=tk.BOTH, expand=1)

        text_widget = tk.Text(summary_frame, wrap=tk.WORD)
        text_widget.insert(tk.END, summary.to_string())
        text_widget.pack(fill=tk.BOTH, expand=1)
        text_widget.config(state=tk.DISABLED)
    else:
        messagebox.showwarning("Warning", "Please load a dataset first")

# Function to reset the application
def reset_app():
    global df
    df = None
    column_var.set("")
    x_column_var.set("")  # Clear both column selections
    column_dropdown['menu'].delete(0, 'end')
    x_column_dropdown['menu'].delete(0, 'end')
    messagebox.showinfo("Reset", "Application has been reset.")

# Function to save the plot
def save_plot():
    save_path = filedialog.asksaveasfilename(defaultextension=".png")
    if save_path:
        plt.savefig(save_path)
        messagebox.showinfo("Save Plot", "Plot saved successfully")

# Function to display correlation matrix
def correlation_matrix():
    if df is not None:
        corr_matrix = df.corr()
        plt.figure(figsize=(12, 10))
        sns.heatmap(corr_matrix, annot=True, cmap='YlOrRd', linewidths=0.5)
        plt.title("Correlation Matrix", fontsize=16, fontweight='bold')
        plt.show()
    else:
        messagebox.showwarning("Warning", "Please load a dataset first")

# Function to display pair plot
def pair_plot():
    if df is not None:
        plt.figure(figsize=(12, 10))
        sns.pairplot(df)
        plt.suptitle("Pair Plot", fontsize=16, fontweight='bold')
        plt.show()
    else:
        messagebox.showwarning("Warning", "Please load a dataset first")

# Function to display a bar plot
def bar_plot():
    if df is not None:
        x_col = x_column_var.get()
        y_col = column_var.get()
        plt.figure(figsize=(10, 6))
        sns.barplot(data=df, x=x_col, y=y_col, palette='muted')
        plt.title(f"Bar Plot: {y_col} by {x_col}", fontsize=16, fontweight='bold')
        plt.xlabel(x_col, fontsize=12)
        plt.ylabel(y_col, fontsize=12)
        plt.grid(True)
        plt.show()
    else:
        messagebox.showwarning("Warning", "Please load a dataset first")

# Function to display a violin plot
def violin_plot():
    if df is not None:
        plt.figure(figsize=(10, 6))
        sns.violinplot(data=df, y=column_var.get(), x=x_column_var.get(), palette='Set3')
        plt.title(f"Violin Plot of {column_var.get()}", fontsize=16, fontweight='bold')
        plt.xlabel(x_column_var.get(), fontsize=12)
        plt.ylabel(column_var.get(), fontsize=12)
        plt.grid(True)
        plt.show()
    else:
        messagebox.showwarning("Warning", "Please load a dataset first")

# Function to create an interactive plot using Plotly
def interactive_plot():
    if df is not None:
        x_col = x_column_var.get()
        y_col = column_var.get()
        fig = px.scatter(df, x=x_col, y=y_col, title=f"Interactive Scatter Plot: {y_col} vs {x_col}")
        fig.show()
    else:
        messagebox.showwarning("Warning", "Please load a dataset first")

# Function to perform linear regression
def linear_regression():
    if df is not None:
        x_col = x_column_var.get()
        y_col = column_var.get()
        X = df[x_col]
        y = df[y_col]
        X = sm.add_constant(X)
        model = sm.OLS(y, X).fit()
        predictions = model.predict(X)
        plt.figure(figsize=(10, 6))
        plt.scatter(df[x_col], df[y_col], color='blue', label='Data Points')
        plt.plot(df[x_col], predictions, color='red', label='Regression Line')
        plt.title(f"Linear Regression: {y_col} vs {x_col}", fontsize=16, fontweight='bold')
        plt.xlabel(x_col, fontsize=12)
        plt.ylabel(y_col, fontsize=12)
        plt.legend()
        plt.grid(True)
        plt.show()
        messagebox.showinfo("Linear Regression", model.summary().as_text())
    else:
        messagebox.showwarning("Warning", "Please load a dataset first")

# Function to standardize data
def standardize_data():
    if df is not None:
        scaler = StandardScaler()
        scaled_df = pd.DataFrame(scaler.fit_transform(df), columns=df.columns)
        df.update(scaled_df)
        messagebox.showinfo("Standardization", "Data has been standardized successfully")
        update_column_options()
    else:
        messagebox.showwarning("Warning", "Please load a dataset first")

# Creating the main GUI window
root = tk.Tk()
root.title("Advanced Data Visualization Tool")
root.geometry("900x700")
root.configure(bg='#f0f0f0')

# Creating and placing widgets
frame = Frame(root, bg='#f0f0f0')
frame.pack(pady=20)

load_button = tk.Button(frame, text="Load Dataset", command=load_dataset, bg='#4caf50', fg='white', font=("Arial", 12))
load_button.grid(row=0, column=0, padx=10, pady=10)

summary_button = tk.Button(frame, text="Data Summary", command=data_summary, bg='#2196f3', fg='white', font=("Arial", 12))
summary_button.grid(row=0, column=1, padx=10, pady=10)

reset_button = tk.Button(frame, text="Reset", command=reset_app, bg='#f44336', fg='white', font=("Arial", 12))
reset_button.grid(row=0, column=2, padx=10, pady=10)

column_var = StringVar()
column_var.set("Select Column")
x_column_var = StringVar()
x_column_var.set("Select X-Axis Column")

column_dropdown = OptionMenu(frame, column_var, "Select Column")
column_dropdown.config(width=15, font=("Arial", 12))
column_dropdown.grid(row=1, column=0, padx=10, pady=10)

x_column_dropdown = OptionMenu(frame, x_column_var, "Select X-Axis Column")
x_column_dropdown.config(width=15, font=("Arial", 12))
x_column_dropdown.grid(row=1, column=1, padx=10, pady=10)

plot_buttons_frame = Frame(root, bg='#f0f0f0')
plot_buttons_frame.pack(pady=20)

scatter_button = tk.Button(plot_buttons_frame, text="Scatter Plot", command=scatter_plot, bg='#9c27b0', fg='white', font=("Arial", 12))
scatter_button.grid(row=0, column=0, padx=10, pady=10)

hist_button = tk.Button(plot_buttons_frame, text="Histogram", command=histogram, bg='#e91e63', fg='white', font=("Arial", 12))
hist_button.grid(row=0, column=1, padx=10, pady=10)

line_button = tk.Button(plot_buttons_frame, text="Line Plot", command=line_plot, bg='#ff9800', fg='white', font=("Arial", 12))
line_button.grid(row=0, column=2, padx=10, pady=10)

box_button = tk.Button(plot_buttons_frame, text="Box Plot", command=box_plot, bg='#673ab7', fg='white', font=("Arial", 12))
box_button.grid(row=0, column=3, padx=10, pady=10)

bar_button = tk.Button(plot_buttons_frame, text="Bar Plot", command=bar_plot, bg='#3f51b5', fg='white', font=("Arial", 12))
bar_button.grid(row=1, column=0, padx=10, pady=10)

violin_button = tk.Button(plot_buttons_frame, text="Violin Plot", command=violin_plot, bg='#00bcd4', fg='white', font=("Arial", 12))
violin_button.grid(row=1, column=1, padx=10, pady=10)

corr_button = tk.Button(plot_buttons_frame, text="Correlation Matrix", command=correlation_matrix, bg='#4caf50', fg='white', font=("Arial", 12))
corr_button.grid(row=1, column=2, padx=10, pady=10)

pair_button = tk.Button(plot_buttons_frame, text="Pair Plot", command=pair_plot, bg='#009688', fg='white', font=("Arial", 12))
pair_button.grid(row=1, column=3, padx=10, pady=10)

interactive_button = tk.Button(plot_buttons_frame, text="Interactive Plot", command=interactive_plot, bg='#ffc107', fg='black', font=("Arial", 12))
interactive_button.grid(row=2, column=0, padx=10, pady=10)

regression_button = tk.Button(plot_buttons_frame, text="Linear Regression", command=linear_regression, bg='#ff5722', fg='white', font=("Arial", 12))
regression_button.grid(row=2, column=1, padx=10, pady=10)

standardize_button = tk.Button(plot_buttons_frame, text="Standardize Data", command=standardize_data, bg='#795548', fg='white', font=("Arial", 12))
standardize_button.grid(row=2, column=2, padx=10, pady=10)

save_button = tk.Button(plot_buttons_frame, text="Save Plot", command=save_plot, bg='#607d8b', fg='white', font=("Arial", 12))
save_button.grid(row=2, column=3, padx=10, pady=10)

# Starting the GUI event loop
root.mainloop()
