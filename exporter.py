"""
Export module for generating visual summaries and insights.
"""

import pandas as pd
import os
from typing import Dict, List, Optional
from datetime import datetime
import json


class ReportExporter:
    """Class for exporting analysis results and insights."""
    
    def __init__(self, output_dir: str = "output"):
        """
        Initialize exporter.
        
        Args:
            output_dir: Directory to save exported files
        """
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
    
    def generate_insights(self, analyzer, season_metrics: Dict = None,
                         top_scorers: pd.DataFrame = None,
                         strike_rates: pd.DataFrame = None,
                         win_rates: pd.DataFrame = None) -> List[str]:
        """
        Generate short insights from the analysis.
        
        Args:
            analyzer: SportsDataAnalyzer instance
            season_metrics: Dictionary with season metrics
            top_scorers: DataFrame with top scorers
            strike_rates: DataFrame with strike rates
            win_rates: DataFrame with win rates
            
        Returns:
            List of insight strings
        """
        insights = []
        
        # Top scorers insights
        if top_scorers is not None and len(top_scorers) > 0:
            top_player = top_scorers.iloc[0]
            insights.append(f"🏆 Top Scorer: {top_player['player']} with {int(top_player['total_runs'])} runs")
            
            if len(top_scorers) > 1:
                second_player = top_scorers.iloc[1]
                gap = int(top_player['total_runs'] - second_player['total_runs'])
                insights.append(f"   Runner-up: {second_player['player']} ({int(second_player['total_runs'])} runs, {gap} runs behind)")
        
        # Strike rate insights
        if strike_rates is not None and len(strike_rates) > 0:
            top_sr_player = strike_rates.iloc[0]
            insights.append(f"⚡ Highest Strike Rate: {top_sr_player['player']} ({top_sr_player['strike_rate']:.1f})")
        
        # Win rate insights
        if win_rates is not None and len(win_rates) > 0:
            top_team = win_rates.iloc[0]
            insights.append(f"🏅 Best Win Rate: {top_team['team']} ({top_team['win_rate']:.1f}% - {int(top_team['matches_won'])}/{int(top_team['matches_played'])} matches)")
            
            if len(win_rates) > 1:
                worst_team = win_rates.iloc[-1]
                insights.append(f"   Lowest Win Rate: {worst_team['team']} ({worst_team['win_rate']:.1f}%)")
        
        # Season comparison insights
        if season_metrics:
            seasons = sorted(season_metrics.keys())
            if len(seasons) > 1:
                insights.append(f"\n📊 Season Analysis ({len(seasons)} seasons):")
                
                # Find most consistent top scorer
                top_scorers_by_season = {}
                for season in seasons:
                    top = season_metrics[season]['top_scorers']
                    if len(top) > 0:
                        top_scorers_by_season[season] = top.iloc[0]['player']
                
                # Count occurrences
                from collections import Counter
                scorer_counts = Counter(top_scorers_by_season.values())
                if scorer_counts:
                    most_frequent = scorer_counts.most_common(1)[0]
                    insights.append(f"   Most frequent top scorer: {most_frequent[0]} ({most_frequent[1]} times)")
        
        return insights
    
    def export_to_excel(self, data_dict: Dict[str, pd.DataFrame], filename: str = "analysis_results.xlsx"):
        """
        Export multiple DataFrames to an Excel file with multiple sheets.
        
        Args:
            data_dict: Dictionary with sheet name as key and DataFrame as value
            filename: Output filename
        """
        filepath = os.path.join(self.output_dir, filename)
        
        with pd.ExcelWriter(filepath, engine='openpyxl') as writer:
            for sheet_name, df in data_dict.items():
                # Truncate sheet name if too long (Excel limit is 31 characters)
                sheet_name = sheet_name[:31]
                df.to_excel(writer, sheet_name=sheet_name, index=False)
        
        print(f"✓ Exported Excel file: {filepath}")
        return filepath
    
    def export_to_csv(self, df: pd.DataFrame, filename: str):
        """
        Export DataFrame to CSV.
        
        Args:
            df: DataFrame to export
            filename: Output filename
        """
        filepath = os.path.join(self.output_dir, filename)
        df.to_csv(filepath, index=False)
        print(f"✓ Exported CSV file: {filepath}")
        return filepath
    
    def generate_summary_report(self, insights: List[str], visualizations: List[str] = None,
                               output_format: str = 'txt') -> str:
        """
        Generate a text summary report with insights.
        
        Args:
            insights: List of insight strings
            visualizations: List of visualization file paths
            output_format: Output format ('txt' or 'md')
            
        Returns:
            Path to saved report file
        """
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        if output_format == 'md':
            report = f"# IPL/Sports Data Analysis Report\n\n"
            report += f"**Generated:** {timestamp}\n\n"
            report += "## Key Insights\n\n"
            
            for insight in insights:
                report += f"- {insight}\n"
            
            if visualizations:
                report += "\n## Visualizations Generated\n\n"
                for viz in visualizations:
                    report += f"- `{os.path.basename(viz)}`\n"
            
            filename = "analysis_report.md"
        else:
            report = "=" * 60 + "\n"
            report += "IPL/SPORTS DATA ANALYSIS REPORT\n"
            report += "=" * 60 + "\n\n"
            report += f"Generated: {timestamp}\n\n"
            report += "KEY INSIGHTS:\n"
            report += "-" * 60 + "\n"
            
            for insight in insights:
                report += f"{insight}\n"
            
            if visualizations:
                report += "\n" + "-" * 60 + "\n"
                report += "VISUALIZATIONS GENERATED:\n"
                report += "-" * 60 + "\n"
                for viz in visualizations:
                    report += f"  - {os.path.basename(viz)}\n"
            
            filename = "analysis_report.txt"
        
        filepath = os.path.join(self.output_dir, filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(report)
        
        print(f"✓ Generated report: {filepath}")
        return filepath
    
    def export_comparison_report(self, comparison_df: pd.DataFrame, 
                                player_trends: List[Dict] = None) -> str:
        """
        Export player comparison report.
        
        Args:
            comparison_df: DataFrame with player comparison data
            player_trends: List of trend dictionaries
            
        Returns:
            Path to saved report
        """
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        report = "=" * 70 + "\n"
        report += "PLAYER COMPARISON REPORT\n"
        report += "=" * 70 + "\n\n"
        report += f"Generated: {timestamp}\n\n"
        
        # Add comparison table
        report += "PLAYER COMPARISON SUMMARY:\n"
        report += "-" * 70 + "\n"
        report += comparison_df.to_string(index=False)
        report += "\n\n"
        
        # Add trend analysis
        if player_trends:
            report += "TREND ANALYSIS:\n"
            report += "-" * 70 + "\n"
            for trend in player_trends:
                report += f"\n{trend['player']}:\n"
                report += f"  Trend: {trend['trend']}\n"
                report += f"  Improvement: {trend['improvement']}%\n"
                report += f"  Seasons Played: {trend['seasons_played']}\n"
        
        filepath = os.path.join(self.output_dir, "player_comparison_report.txt")
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(report)
        
        print(f"✓ Generated comparison report: {filepath}")
        return filepath
