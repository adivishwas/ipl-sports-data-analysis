# IPL/Sports Data Analysis Tool

A comprehensive Python tool for analyzing IPL (Indian Premier League) and other sports match/player data from CSV files. This tool extracts key metrics, creates visualizations, compares player performance, and generates insights.

## Features

- **Top Scorers Analysis**: Identify top run-scorers from player/match data
- **Strike Rate Calculation**: Calculate and rank players by strike rate
- **Team Win Rates**: Analyze team performance and win percentages
- **Per-Season Metrics**: Compare performance across different seasons
- **Per-Player Analysis**: Track individual player performance over time
- **Player Comparison**: Compare multiple players across seasons
- **Visualizations**: Generate charts and graphs for all metrics
- **Export Functionality**: Export results to Excel, CSV, and text reports
- **Insights Generation**: Automatically generate key insights from the data

## Installation

1. Clone or download this repository

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage

Analyze matches and players data:
```bash
python main.py --matches matches.csv --players players.csv
```

### Filter by Season

Analyze data for a specific season:
```bash
python main.py --matches matches.csv --players players.csv --season 2023
```

### Compare Players

Compare performance of multiple players:
```bash
python main.py --matches matches.csv --compare-players "Virat Kohli" "MS Dhoni" "Rohit Sharma"
```

### Export to Excel

Export all results to an Excel file:
```bash
python main.py --matches matches.csv --players players.csv --export-excel
```

### Customize Output

Specify custom output directory and number of top players:
```bash
python main.py --matches matches.csv --players players.csv --top-n 20 --output-dir my_results
```

## CSV File Format

The tool is flexible and can work with various CSV formats. It automatically detects common column names:

### Matches CSV
Expected columns (flexible naming):
- `season` or `year` - Season/year identifier
- `team1`, `team_1` - First team name
- `team2`, `team_2` - Second team name
- `winner`, `winning_team` - Winning team name
- `batsman`, `batter`, `striker` - Batsman name
- `runs`, `batsman_runs` - Runs scored

### Players CSV
Expected columns (flexible naming):
- `player`, `player_name`, `batsman` - Player name
- `season` or `year` - Season identifier
- `runs`, `total_runs`, `runs_scored` - Total runs
- `balls`, `balls_faced`, `deliveries` - Balls faced

## Output Files

All outputs are saved in the `output/` directory (or custom directory if specified):

- **Visualizations**: PNG images of charts and graphs
  - `top_scorers_[season].png` - Top scorers bar chart
  - `strike_rates_[season].png` - Strike rates bar chart
  - `win_rates_[season].png` - Team win rates chart
  - `season_comparison_[metric].png` - Cross-season comparisons
  - `player_[name].png` - Individual player performance
  - `player_comparison_[metric].png` - Multi-player comparisons

- **Reports**: Text and markdown reports
  - `analysis_report.txt` - Main summary report with insights
  - `player_comparison_report.txt` - Detailed player comparison

- **Data Exports** (if `--export-excel` is used):
  - `analysis_results.xlsx` - Excel file with multiple sheets

## Example Workflow

1. **Prepare your CSV files** with match and/or player data

2. **Run basic analysis**:
   ```bash
   python main.py --matches matches.csv --players players.csv
   ```

3. **Review generated visualizations** in the `output/` folder

4. **Check insights** in `output/analysis_report.txt`

5. **Compare specific players**:
   ```bash
   python main.py --matches matches.csv --compare-players "Player1" "Player2"
   ```

6. **Export to Excel** for further analysis:
   ```bash
   python main.py --matches matches.csv --players players.csv --export-excel
   ```

## Project Structure

```
.
├── main.py              # Main script entry point
├── analyzer.py          # Core data analysis logic
├── visualizer.py        # Visualization generation
├── comparator.py        # Player comparison functionality
├── exporter.py          # Export and report generation
├── requirements.txt     # Python dependencies
├── README.md           # This file
└── output/             # Generated output files (created automatically)
```

## Dependencies

- `pandas` - Data manipulation and analysis
- `matplotlib` - Plotting and visualization
- `seaborn` - Statistical data visualization
- `numpy` - Numerical computing
- `openpyxl` - Excel file support

## Troubleshooting

### No data found
- Ensure CSV files have the correct column names (see CSV Format section)
- Check that CSV files are properly formatted and readable
- Verify file paths are correct

### Missing visualizations
- Some visualizations require specific data columns
- Check that your CSV files contain the necessary data

### Player not found
- Ensure player names match exactly (case-insensitive matching is used)
- Check that the player exists in your dataset

## License

This project is open source and available for educational and personal use.

## Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.
