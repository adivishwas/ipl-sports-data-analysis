"""
Player comparison module for analyzing performance across seasons.
"""

import pandas as pd
from typing import List, Dict, Optional
from analyzer import SportsDataAnalyzer


class PlayerComparator:
    """Class for comparing player performance across seasons."""
    
    def __init__(self, analyzer: SportsDataAnalyzer):
        """
        Initialize comparator with analyzer instance.
        
        Args:
            analyzer: SportsDataAnalyzer instance
        """
        self.analyzer = analyzer
    
    def compare_players(self, player_names: List[str]) -> Dict[str, pd.DataFrame]:
        """
        Compare multiple players across all seasons.
        
        Args:
            player_names: List of player names to compare
            
        Returns:
            Dictionary with player name as key and performance DataFrame as value
        """
        players_data = {}
        
        for player_name in player_names:
            performance = self.analyzer.get_player_performance(player_name)
            if len(performance) > 0:
                players_data[player_name] = performance
        
        return players_data
    
    def get_best_season(self, player_name: str, metric: str = 'runs') -> Optional[Dict]:
        """
        Get the best season for a player based on a metric.
        
        Args:
            player_name: Name of the player
            metric: Metric to evaluate ('runs', 'strike_rate', etc.)
            
        Returns:
            Dictionary with season and value, or None if player not found
        """
        performance = self.analyzer.get_player_performance(player_name)
        
        if len(performance) == 0:
            return None
        
        if metric not in performance.columns:
            return None
        
        best_idx = performance[metric].idxmax()
        best_season_data = performance.loc[best_idx]
        
        return {
            'player': player_name,
            'season': best_season_data['season'],
            'metric': metric,
            'value': best_season_data[metric]
        }
    
    def get_improvement_trend(self, player_name: str, metric: str = 'runs') -> Dict:
        """
        Analyze improvement trend for a player.
        
        Args:
            player_name: Name of the player
            metric: Metric to analyze
            
        Returns:
            Dictionary with trend analysis
        """
        performance = self.analyzer.get_player_performance(player_name)
        
        if len(performance) == 0 or metric not in performance.columns:
            return {
                'player': player_name,
                'trend': 'No data available',
                'improvement': 0
            }
        
        performance_sorted = performance.sort_values('season')
        
        first_value = performance_sorted[metric].iloc[0]
        last_value = performance_sorted[metric].iloc[-1]
        
        improvement = ((last_value - first_value) / first_value * 100) if first_value > 0 else 0
        
        # Determine trend
        if improvement > 10:
            trend = 'Improving'
        elif improvement < -10:
            trend = 'Declining'
        else:
            trend = 'Stable'
        
        return {
            'player': player_name,
            'trend': trend,
            'improvement': round(improvement, 2),
            'first_season_value': first_value,
            'last_season_value': last_value,
            'seasons_played': len(performance_sorted)
        }
    
    def compare_players_summary(self, player_names: List[str]) -> pd.DataFrame:
        """
        Create a summary comparison of multiple players.
        
        Args:
            player_names: List of player names
            
        Returns:
            DataFrame with comparison summary
        """
        summary_data = []
        
        for player_name in player_names:
            performance = self.analyzer.get_player_performance(player_name)
            
            if len(performance) > 0:
                total_runs = performance['runs'].sum() if 'runs' in performance.columns else 0
                avg_runs = performance['runs'].mean() if 'runs' in performance.columns else 0
                seasons = len(performance)
                
                best_season = self.get_best_season(player_name, 'runs')
                trend = self.get_improvement_trend(player_name, 'runs')
                
                summary_data.append({
                    'player': player_name,
                    'total_runs': total_runs,
                    'avg_runs_per_season': round(avg_runs, 2),
                    'seasons_played': seasons,
                    'best_season': best_season['season'] if best_season else 'N/A',
                    'best_season_runs': best_season['value'] if best_season else 0,
                    'trend': trend['trend'],
                    'improvement_%': trend['improvement']
                })
        
        return pd.DataFrame(summary_data)
