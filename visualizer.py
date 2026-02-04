"""
Visualization module for IPL/Sports data analysis.
Creates various charts and graphs for match and player metrics.
"""

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from typing import Optional, List
import os

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)


class DataVisualizer:
    """Class for creating visualizations from sports data."""
    
    def __init__(self, output_dir: str = "output"):
        """
        Initialize visualizer.
        
        Args:
            output_dir: Directory to save visualization files
        """
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
    
    def plot_top_scorers(self, top_scorers_df: pd.DataFrame, season: Optional[str] = None, 
                         n: int = 10, save: bool = True) -> str:
        """
        Create bar chart for top scorers.
        
        Args:
            top_scorers_df: DataFrame with top scorers data
            season: Season name for title
            n: Number of players to show
            save: Whether to save the plot
            
        Returns:
            Path to saved file
        """
        fig, ax = plt.subplots(figsize=(12, 7))
        
        # Take top n
        data = top_scorers_df.head(n)
        
        # Create bar plot
        bars = ax.barh(range(len(data)), data['total_runs'], 
                       color=sns.color_palette("viridis", len(data)))
        
        # Customize
        ax.set_yticks(range(len(data)))
        ax.set_yticklabels(data['player'], fontsize=10)
        ax.set_xlabel('Total Runs', fontsize=12, fontweight='bold')
        ax.set_title(f'Top {n} Scorers{" - " + season if season else ""}', 
                    fontsize=14, fontweight='bold', pad=20)
        
        # Add value labels on bars
        for i, (idx, row) in enumerate(data.iterrows()):
            ax.text(row['total_runs'] + 10, i, f"{int(row['total_runs'])}", 
                   va='center', fontsize=9)
        
        ax.invert_yaxis()
        plt.tight_layout()
        
        filename = f"top_scorers_{season.replace(' ', '_') if season else 'all'}.png"
        filepath = os.path.join(self.output_dir, filename)
        
        if save:
            plt.savefig(filepath, dpi=300, bbox_inches='tight')
            print(f"✓ Saved: {filepath}")
        
        plt.close()
        return filepath
    
    def plot_strike_rates(self, strike_rates_df: pd.DataFrame, season: Optional[str] = None,
                         n: int = 15, save: bool = True) -> str:
        """
        Create bar chart for strike rates.
        
        Args:
            strike_rates_df: DataFrame with strike rates data
            season: Season name for title
            n: Number of players to show
            save: Whether to save the plot
            
        Returns:
            Path to saved file
        """
        fig, ax = plt.subplots(figsize=(12, 7))
        
        # Take top n
        data = strike_rates_df.head(n)
        
        # Create bar plot
        bars = ax.barh(range(len(data)), data['strike_rate'],
                      color=sns.color_palette("plasma", len(data)))
        
        # Customize
        ax.set_yticks(range(len(data)))
        ax.set_yticklabels(data['player'], fontsize=10)
        ax.set_xlabel('Strike Rate', fontsize=12, fontweight='bold')
        ax.set_title(f'Top {n} Strike Rates{" - " + season if season else ""}',
                    fontsize=14, fontweight='bold', pad=20)
        
        # Add value labels
        for i, (idx, row) in enumerate(data.iterrows()):
            ax.text(row['strike_rate'] + 1, i, f"{row['strike_rate']:.1f}",
                   va='center', fontsize=9)
        
        ax.invert_yaxis()
        plt.tight_layout()
        
        filename = f"strike_rates_{season.replace(' ', '_') if season else 'all'}.png"
        filepath = os.path.join(self.output_dir, filename)
        
        if save:
            plt.savefig(filepath, dpi=300, bbox_inches='tight')
            print(f"✓ Saved: {filepath}")
        
        plt.close()
        return filepath
    
    def plot_team_win_rates(self, win_rates_df: pd.DataFrame, season: Optional[str] = None,
                           save: bool = True) -> str:
        """
        Create bar chart for team win rates.
        
        Args:
            win_rates_df: DataFrame with win rates data
            season: Season name for title
            save: Whether to save the plot
            
        Returns:
            Path to saved file
        """
        fig, ax = plt.subplots(figsize=(12, 7))
        
        # Create bar plot
        bars = ax.barh(range(len(win_rates_df)), win_rates_df['win_rate'],
                      color=sns.color_palette("coolwarm", len(win_rates_df)))
        
        # Customize
        ax.set_yticks(range(len(win_rates_df)))
        ax.set_yticklabels(win_rates_df['team'], fontsize=10)
        ax.set_xlabel('Win Rate (%)', fontsize=12, fontweight='bold')
        ax.set_title(f'Team Win Rates{" - " + season if season else ""}',
                    fontsize=14, fontweight='bold', pad=20)
        
        # Add value labels
        for i, (idx, row) in enumerate(win_rates_df.iterrows()):
            ax.text(row['win_rate'] + 1, i, f"{row['win_rate']:.1f}%",
                   va='center', fontsize=9)
            # Also show matches won/played
            ax.text(row['win_rate'] + 1, i - 0.15, 
                   f"({int(row['matches_won'])}/{int(row['matches_played'])})",
                   va='center', fontsize=8, style='italic')
        
        ax.invert_yaxis()
        plt.tight_layout()
        
        filename = f"win_rates_{season.replace(' ', '_') if season else 'all'}.png"
        filepath = os.path.join(self.output_dir, filename)
        
        if save:
            plt.savefig(filepath, dpi=300, bbox_inches='tight')
            print(f"✓ Saved: {filepath}")
        
        plt.close()
        return filepath
    
    def plot_season_comparison(self, season_metrics: dict, metric_type: str = 'runs',
                              save: bool = True) -> str:
        """
        Compare metrics across seasons.
        
        Args:
            season_metrics: Dictionary with season as key and metrics as value
            metric_type: Type of metric to compare ('runs', 'strike_rate', 'win_rate')
            save: Whether to save the plot
            
        Returns:
            Path to saved file
        """
        fig, ax = plt.subplots(figsize=(14, 8))
        
        seasons = sorted(season_metrics.keys())
        
        if metric_type == 'runs':
            # Compare top scorer totals across seasons
            data = []
            for season in seasons:
                top_scorers = season_metrics[season]['top_scorers']
                if len(top_scorers) > 0:
                    data.append({
                        'season': season,
                        'top_scorer': top_scorers.iloc[0]['player'],
                        'runs': top_scorers.iloc[0]['total_runs']
                    })
            
            if data:
                df = pd.DataFrame(data)
                bars = ax.bar(range(len(df)), df['runs'], 
                             color=sns.color_palette("Set2", len(df)))
                ax.set_xticks(range(len(df)))
                ax.set_xticklabels(df['season'], rotation=45, ha='right')
                ax.set_ylabel('Runs', fontsize=12, fontweight='bold')
                ax.set_title('Top Scorer Runs Across Seasons', fontsize=14, fontweight='bold')
                
                # Add labels
                for i, (idx, row) in enumerate(df.iterrows()):
                    ax.text(i, row['runs'] + 10, f"{int(row['runs'])}\n{row['top_scorer']}",
                           ha='center', va='bottom', fontsize=9)
        
        elif metric_type == 'win_rate':
            # Compare team win rates across seasons
            all_teams = set()
            for season in seasons:
                win_rates = season_metrics[season]['win_rates']
                all_teams.update(win_rates['team'].unique())
            
            # Create line plot for each team
            for team in sorted(all_teams):
                team_rates = []
                team_seasons = []
                for season in seasons:
                    win_rates = season_metrics[season]['win_rates']
                    team_data = win_rates[win_rates['team'] == team]
                    if len(team_data) > 0:
                        team_rates.append(team_data.iloc[0]['win_rate'])
                        team_seasons.append(season)
                
                if team_rates:
                    ax.plot(team_seasons, team_rates, marker='o', label=team, linewidth=2)
            
            ax.set_xlabel('Season', fontsize=12, fontweight='bold')
            ax.set_ylabel('Win Rate (%)', fontsize=12, fontweight='bold')
            ax.set_title('Team Win Rates Across Seasons', fontsize=14, fontweight='bold')
            ax.legend(bbox_to_anchor=(1.05, 1), loc='upper left', fontsize=9)
            plt.xticks(rotation=45)
        
        plt.tight_layout()
        
        filename = f"season_comparison_{metric_type}.png"
        filepath = os.path.join(self.output_dir, filename)
        
        if save:
            plt.savefig(filepath, dpi=300, bbox_inches='tight')
            print(f"✓ Saved: {filepath}")
        
        plt.close()
        return filepath
    
    def plot_player_performance(self, player_performance_df: pd.DataFrame, 
                               player_name: str, save: bool = True) -> str:
        """
        Plot player performance across seasons.
        
        Args:
            player_performance_df: DataFrame with player performance by season
            player_name: Name of the player
            save: Whether to save the plot
            
        Returns:
            Path to saved file
        """
        if len(player_performance_df) == 0:
            print(f"No data found for player: {player_name}")
            return ""
        
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
        
        # Sort by season
        player_performance_df = player_performance_df.sort_values('season')
        
        # Plot 1: Runs across seasons
        if 'runs' in player_performance_df.columns:
            ax1.plot(player_performance_df['season'], player_performance_df['runs'],
                    marker='o', linewidth=2, markersize=8, color='#2E86AB')
            ax1.fill_between(player_performance_df['season'], player_performance_df['runs'],
                            alpha=0.3, color='#2E86AB')
            ax1.set_xlabel('Season', fontsize=11, fontweight='bold')
            ax1.set_ylabel('Total Runs', fontsize=11, fontweight='bold')
            ax1.set_title(f'{player_name} - Runs by Season', fontsize=12, fontweight='bold')
            ax1.grid(True, alpha=0.3)
            plt.setp(ax1.xaxis.get_majorticklabels(), rotation=45, ha='right')
        
        # Plot 2: Matches played (if available)
        if 'matches' in player_performance_df.columns:
            ax2.bar(player_performance_df['season'], player_performance_df['matches'],
                   color='#A23B72', alpha=0.7)
            ax2.set_xlabel('Season', fontsize=11, fontweight='bold')
            ax2.set_ylabel('Matches Played', fontsize=11, fontweight='bold')
            ax2.set_title(f'{player_name} - Matches by Season', fontsize=12, fontweight='bold')
            ax2.grid(True, alpha=0.3, axis='y')
            plt.setp(ax2.xaxis.get_majorticklabels(), rotation=45, ha='right')
        
        plt.suptitle(f'{player_name} - Performance Analysis', fontsize=14, fontweight='bold', y=1.02)
        plt.tight_layout()
        
        filename = f"player_{player_name.replace(' ', '_')}.png"
        filepath = os.path.join(self.output_dir, filename)
        
        if save:
            plt.savefig(filepath, dpi=300, bbox_inches='tight')
            print(f"✓ Saved: {filepath}")
        
        plt.close()
        return filepath
    
    def plot_player_comparison(self, players_data: dict, metric: str = 'runs',
                              save: bool = True) -> str:
        """
        Compare multiple players across seasons.
        
        Args:
            players_data: Dictionary with player name as key and performance DataFrame as value
            metric: Metric to compare ('runs', 'strike_rate', etc.)
            save: Whether to save the plot
            
        Returns:
            Path to saved file
        """
        fig, ax = plt.subplots(figsize=(14, 8))
        
        for player_name, df in players_data.items():
            if len(df) > 0 and metric in df.columns:
                df_sorted = df.sort_values('season')
                ax.plot(df_sorted['season'], df_sorted[metric], 
                       marker='o', label=player_name, linewidth=2, markersize=8)
        
        ax.set_xlabel('Season', fontsize=12, fontweight='bold')
        ax.set_ylabel(metric.replace('_', ' ').title(), fontsize=12, fontweight='bold')
        ax.set_title(f'Player Comparison - {metric.replace("_", " ").title()}', 
                    fontsize=14, fontweight='bold')
        ax.legend(bbox_to_anchor=(1.05, 1), loc='upper left', fontsize=10)
        ax.grid(True, alpha=0.3)
        plt.xticks(rotation=45)
        plt.tight_layout()
        
        filename = f"player_comparison_{metric}.png"
        filepath = os.path.join(self.output_dir, filename)
        
        if save:
            plt.savefig(filepath, dpi=300, bbox_inches='tight')
            print(f"✓ Saved: {filepath}")
        
        plt.close()
        return filepath
