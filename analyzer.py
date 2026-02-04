"""
IPL/Sports Data Analyzer
Analyzes match and player CSV data to extract key metrics.
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Tuple, Optional


class SportsDataAnalyzer:
    """Main class for analyzing sports/match data."""
    
    def __init__(self, matches_csv: str = None, players_csv: str = None):
        """
        Initialize the analyzer with CSV file paths.
        
        Args:
            matches_csv: Path to matches CSV file
            players_csv: Path to players CSV file
        """
        self.matches_df = None
        self.players_df = None
        
        if matches_csv:
            self.load_matches(matches_csv)
        if players_csv:
            self.load_players(players_csv)
    
    def load_matches(self, csv_path: str):
        """Load matches data from CSV."""
        try:
            self.matches_df = pd.read_csv(csv_path)
            print(f"✓ Loaded {len(self.matches_df)} matches from {csv_path}")
        except Exception as e:
            print(f"Error loading matches CSV: {e}")
    
    def load_players(self, csv_path: str):
        """Load players data from CSV."""
        try:
            self.players_df = pd.read_csv(csv_path)
            print(f"✓ Loaded {len(self.players_df)} player records from {csv_path}")
        except Exception as e:
            print(f"Error loading players CSV: {e}")
    
    def get_top_scorers(self, n: int = 10, season: Optional[str] = None) -> pd.DataFrame:
        """
        Get top N scorers.
        
        Args:
            n: Number of top scorers to return
            season: Optional season filter
            
        Returns:
            DataFrame with top scorers
        """
        if self.players_df is None:
            raise ValueError("Players data not loaded. Please load players CSV first.")
        
        df = self.players_df.copy()
        
        # Filter by season if provided
        if season and 'season' in df.columns:
            df = df[df['season'] == season]
        
        # Try common column names for runs
        runs_col = None
        for col in ['runs', 'total_runs', 'runs_scored', 'score']:
            if col in df.columns:
                runs_col = col
                break
        
        if runs_col is None:
            # If no runs column, try to aggregate from match data
            return self._get_top_scorers_from_matches(n, season)
        
        # Group by player and sum runs
        player_col = None
        for col in ['player', 'player_name', 'batsman', 'batter']:
            if col in df.columns:
                player_col = col
                break
        
        if player_col is None:
            raise ValueError("Could not find player name column in data")
        
        top_scorers = df.groupby(player_col)[runs_col].sum().reset_index()
        top_scorers.columns = ['player', 'total_runs']
        top_scorers = top_scorers.sort_values('total_runs', ascending=False).head(n)
        
        return top_scorers
    
    def _get_top_scorers_from_matches(self, n: int, season: Optional[str] = None) -> pd.DataFrame:
        """Extract top scorers from match-level data."""
        if self.matches_df is None:
            raise ValueError("Matches data not loaded.")
        
        df = self.matches_df.copy()
        
        if season and 'season' in df.columns:
            df = df[df['season'] == season]
        
        # Try to find batsman and runs columns
        batsman_col = None
        runs_col = None
        
        for col in ['batsman', 'batter', 'player', 'striker']:
            if col in df.columns:
                batsman_col = col
                break
        
        for col in ['runs', 'batsman_runs', 'total_runs']:
            if col in df.columns:
                runs_col = col
                break
        
        if batsman_col and runs_col:
            top_scorers = df.groupby(batsman_col)[runs_col].sum().reset_index()
            top_scorers.columns = ['player', 'total_runs']
            top_scorers = top_scorers.sort_values('total_runs', ascending=False).head(n)
            return top_scorers
        
        raise ValueError("Could not find required columns for top scorers analysis")
    
    def get_strike_rates(self, min_balls: int = 30, season: Optional[str] = None) -> pd.DataFrame:
        """
        Calculate strike rates for players.
        
        Args:
            min_balls: Minimum balls faced to be included
            season: Optional season filter
            
        Returns:
            DataFrame with player strike rates
        """
        if self.players_df is None and self.matches_df is None:
            raise ValueError("No data loaded.")
        
        # Try to calculate from players data first
        if self.players_df is not None:
            df = self.players_df.copy()
            
            if season and 'season' in df.columns:
                df = df[df['season'] == season]
            
            # Find relevant columns
            runs_col = None
            balls_col = None
            player_col = None
            
            for col in ['runs', 'total_runs', 'runs_scored']:
                if col in df.columns:
                    runs_col = col
                    break
            
            for col in ['balls', 'balls_faced', 'deliveries']:
                if col in df.columns:
                    balls_col = col
                    break
            
            for col in ['player', 'player_name', 'batsman']:
                if col in df.columns:
                    player_col = col
                    break
            
            if runs_col and balls_col and player_col:
                strike_rates = df.groupby(player_col).agg({
                    runs_col: 'sum',
                    balls_col: 'sum'
                }).reset_index()
                
                strike_rates['strike_rate'] = (strike_rates[runs_col] / strike_rates[balls_col] * 100).round(2)
                strike_rates = strike_rates[strike_rates[balls_col] >= min_balls]
                strike_rates = strike_rates.sort_values('strike_rate', ascending=False)
                strike_rates.columns = ['player', 'total_runs', 'balls_faced', 'strike_rate']
                
                return strike_rates[['player', 'strike_rate', 'total_runs', 'balls_faced']]
        
        # Fallback to match data
        return self._get_strike_rates_from_matches(min_balls, season)
    
    def _get_strike_rates_from_matches(self, min_balls: int, season: Optional[str] = None) -> pd.DataFrame:
        """Calculate strike rates from match-level data."""
        if self.matches_df is None:
            raise ValueError("Matches data not loaded.")
        
        df = self.matches_df.copy()
        
        if season and 'season' in df.columns:
            df = df[df['season'] == season]
        
        # Group by batsman and count balls/runs
        batsman_col = None
        for col in ['batsman', 'batter', 'striker']:
            if col in df.columns:
                batsman_col = col
                break
        
        if batsman_col:
            # Count balls (rows) and sum runs
            strike_rates = df.groupby(batsman_col).agg({
                'runs': 'sum' if 'runs' in df.columns else 'count'
            }).reset_index()
            
            # Count balls faced (number of deliveries)
            balls_faced = df.groupby(batsman_col).size().reset_index(name='balls_faced')
            
            strike_rates = strike_rates.merge(balls_faced, on=batsman_col)
            strike_rates['strike_rate'] = (strike_rates['runs'] / strike_rates['balls_faced'] * 100).round(2)
            strike_rates = strike_rates[strike_rates['balls_faced'] >= min_balls]
            strike_rates = strike_rates.sort_values('strike_rate', ascending=False)
            strike_rates.columns = ['player', 'total_runs', 'balls_faced', 'strike_rate']
            
            return strike_rates[['player', 'strike_rate', 'total_runs', 'balls_faced']]
        
        raise ValueError("Could not calculate strike rates from available data")
    
    def get_team_win_rates(self, season: Optional[str] = None) -> pd.DataFrame:
        """
        Calculate win rates for teams.
        
        Args:
            season: Optional season filter
            
        Returns:
            DataFrame with team win rates
        """
        if self.matches_df is None:
            raise ValueError("Matches data not loaded. Please load matches CSV first.")
        
        df = self.matches_df.copy()
        
        if season and 'season' in df.columns:
            df = df[df['season'] == season]
        
        # Find team and winner columns
        team1_col = None
        team2_col = None
        winner_col = None
        
        for col in ['team1', 'team_1', 'team_one']:
            if col in df.columns:
                team1_col = col
                break
        
        for col in ['team2', 'team_2', 'team_two']:
            if col in df.columns:
                team2_col = col
                break
        
        for col in ['winner', 'winning_team', 'match_winner']:
            if col in df.columns:
                winner_col = col
                break
        
        if not (team1_col and team2_col and winner_col):
            raise ValueError("Could not find required team/winner columns")
        
        # Get all teams
        all_teams = pd.concat([df[team1_col], df[team2_col]]).unique()
        
        win_rates = []
        for team in all_teams:
            # Count matches played
            matches_played = len(df[(df[team1_col] == team) | (df[team2_col] == team)])
            
            # Count matches won
            matches_won = len(df[df[winner_col] == team])
            
            win_rate = (matches_won / matches_played * 100) if matches_played > 0 else 0
            
            win_rates.append({
                'team': team,
                'matches_played': matches_played,
                'matches_won': matches_won,
                'win_rate': round(win_rate, 2)
            })
        
        win_rates_df = pd.DataFrame(win_rates)
        win_rates_df = win_rates_df.sort_values('win_rate', ascending=False)
        
        return win_rates_df
    
    def get_season_metrics(self) -> Dict[str, pd.DataFrame]:
        """
        Get metrics grouped by season.
        
        Returns:
            Dictionary with season as key and metrics DataFrame as value
        """
        if self.matches_df is None and self.players_df is None:
            raise ValueError("No data loaded.")
        
        # Get unique seasons
        df = self.matches_df if self.matches_df is not None else self.players_df
        if 'season' not in df.columns:
            return {}
        
        seasons = df['season'].unique()
        season_metrics = {}
        
        for season in seasons:
            season_str = str(season)
            metrics = {
                'top_scorers': self.get_top_scorers(n=5, season=season_str),
                'strike_rates': self.get_strike_rates(min_balls=20, season=season_str),
                'win_rates': self.get_team_win_rates(season=season_str)
            }
            season_metrics[season_str] = metrics
        
        return season_metrics
    
    def get_player_performance(self, player_name: str) -> pd.DataFrame:
        """
        Get performance metrics for a specific player across seasons.
        
        Args:
            player_name: Name of the player
            
        Returns:
            DataFrame with player performance by season
        """
        if self.players_df is None and self.matches_df is None:
            raise ValueError("No data loaded.")
        
        # Try players data first
        if self.players_df is not None:
            df = self.players_df.copy()
            player_col = None
            for col in ['player', 'player_name', 'batsman']:
                if col in df.columns:
                    player_col = col
                    break
            
            if player_col:
                player_data = df[df[player_col].str.contains(player_name, case=False, na=False)]
                
                if 'season' in player_data.columns:
                    if len(player_data) > 0:
                        return player_data.groupby('season').agg({
                            'runs': 'sum' if 'runs' in player_data.columns else 'count',
                            'balls': 'sum' if 'balls' in player_data.columns else 'count'
                        }).reset_index()
        
        # Fallback to matches data
        if self.matches_df is not None:
            df = self.matches_df.copy()
            batsman_col = None
            for col in ['batsman', 'batter', 'striker']:
                if col in df.columns:
                    batsman_col = col
                    break
            
            if batsman_col:
                player_data = df[df[batsman_col].str.contains(player_name, case=False, na=False)]
                
                if 'season' in player_data.columns and len(player_data) > 0:
                    performance = player_data.groupby('season').agg({
                        'runs': 'sum' if 'runs' in player_data.columns else 'count'
                    }).reset_index()
                    performance['matches'] = player_data.groupby('season').size().values
                    return performance
        
        return pd.DataFrame()  # Return empty DataFrame if player not found
