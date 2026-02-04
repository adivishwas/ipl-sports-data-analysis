"""
Main script for IPL/Sports Data Analysis
Analyzes match and player CSVs to extract insights and generate visualizations.
"""

import argparse
import os
import sys
from analyzer import SportsDataAnalyzer
from visualizer import DataVisualizer
from comparator import PlayerComparator
from exporter import ReportExporter


def main():
    """Main function to run the analysis."""
    parser = argparse.ArgumentParser(description='IPL/Sports Data Analysis Tool')
    parser.add_argument('--matches', type=str, help='Path to matches CSV file')
    parser.add_argument('--players', type=str, help='Path to players CSV file')
    parser.add_argument('--season', type=str, help='Filter by specific season')
    parser.add_argument('--top-n', type=int, default=10, help='Number of top players to show (default: 10)')
    parser.add_argument('--compare-players', nargs='+', help='List of player names to compare')
    parser.add_argument('--output-dir', type=str, default='output', help='Output directory (default: output)')
    parser.add_argument('--export-excel', action='store_true', help='Export results to Excel')
    
    args = parser.parse_args()
    
    # Check if CSV files are provided
    if not args.matches and not args.players:
        print("Error: Please provide at least one CSV file (--matches or --players)")
        print("\nExample usage:")
        print("  python main.py --matches matches.csv --players players.csv")
        print("  python main.py --matches matches.csv --season 2023")
        print("  python main.py --matches matches.csv --compare-players 'Player1' 'Player2'")
        sys.exit(1)
    
    print("=" * 60)
    print("IPL/SPORTS DATA ANALYSIS")
    print("=" * 60)
    print()
    
    # Initialize analyzer
    analyzer = SportsDataAnalyzer(args.matches, args.players)
    
    # Initialize visualizer and exporter
    visualizer = DataVisualizer(output_dir=args.output_dir)
    exporter = ReportExporter(output_dir=args.output_dir)
    
    # Lists to store generated visualizations and data
    visualizations = []
    export_data = {}
    
    try:
        # Get top scorers
        print("\n[1/5] Analyzing top scorers...")
        top_scorers = analyzer.get_top_scorers(n=args.top_n, season=args.season)
        if len(top_scorers) > 0:
            print(f"   Found {len(top_scorers)} top scorers")
            export_data['Top Scorers'] = top_scorers
            viz_path = visualizer.plot_top_scorers(top_scorers, season=args.season, n=args.top_n)
            visualizations.append(viz_path)
        else:
            print("   No top scorers data available")
        
        # Get strike rates
        print("\n[2/5] Analyzing strike rates...")
        strike_rates = analyzer.get_strike_rates(min_balls=20, season=args.season)
        if len(strike_rates) > 0:
            print(f"   Found {len(strike_rates)} players with strike rate data")
            export_data['Strike Rates'] = strike_rates
            viz_path = visualizer.plot_strike_rates(strike_rates, season=args.season, n=15)
            visualizations.append(viz_path)
        else:
            print("   No strike rate data available")
        
        # Get team win rates
        print("\n[3/5] Analyzing team win rates...")
        win_rates = analyzer.get_team_win_rates(season=args.season)
        if len(win_rates) > 0:
            print(f"   Found {len(win_rates)} teams")
            export_data['Team Win Rates'] = win_rates
            viz_path = visualizer.plot_team_win_rates(win_rates, season=args.season)
            visualizations.append(viz_path)
        else:
            print("   No win rate data available")
        
        # Get season metrics (if not filtering by season)
        season_metrics = None
        if not args.season:
            print("\n[4/5] Analyzing per-season metrics...")
            season_metrics = analyzer.get_season_metrics()
            if season_metrics:
                print(f"   Found {len(season_metrics)} seasons")
                # Create season comparison visualizations
                viz_path = visualizer.plot_season_comparison(season_metrics, metric_type='runs')
                visualizations.append(viz_path)
                viz_path = visualizer.plot_season_comparison(season_metrics, metric_type='win_rate')
                visualizations.append(viz_path)
        
        # Player comparison (if requested)
        if args.compare_players:
            print("\n[5/5] Comparing players...")
            comparator = PlayerComparator(analyzer)
            
            # Get comparison data
            players_data = comparator.compare_players(args.compare_players)
            
            if players_data:
                # Generate individual player plots
                for player_name, performance_df in players_data.items():
                    viz_path = visualizer.plot_player_performance(performance_df, player_name)
                    if viz_path:
                        visualizations.append(viz_path)
                
                # Generate comparison plot
                if len(players_data) > 1:
                    viz_path = visualizer.plot_player_comparison(players_data, metric='runs')
                    visualizations.append(viz_path)
                
                # Generate comparison summary
                comparison_summary = comparator.compare_players_summary(args.compare_players)
                export_data['Player Comparison'] = comparison_summary
                
                # Get trends
                player_trends = []
                for player_name in args.compare_players:
                    trend = comparator.get_improvement_trend(player_name)
                    player_trends.append(trend)
                
                # Export comparison report
                exporter.export_comparison_report(comparison_summary, player_trends)
                
                print(f"   Compared {len(players_data)} players")
            else:
                print("   No player data found for comparison")
        else:
            print("\n[5/5] Skipping player comparison (use --compare-players to enable)")
        
        # Generate insights
        print("\n" + "=" * 60)
        print("GENERATING INSIGHTS...")
        print("=" * 60)
        
        insights = exporter.generate_insights(
            analyzer=analyzer,
            season_metrics=season_metrics,
            top_scorers=top_scorers if len(top_scorers) > 0 else None,
            strike_rates=strike_rates if len(strike_rates) > 0 else None,
            win_rates=win_rates if len(win_rates) > 0 else None
        )
        
        # Print insights
        print("\nKEY INSIGHTS:")
        print("-" * 60)
        for insight in insights:
            print(insight)
        
        # Generate summary report
        report_path = exporter.generate_summary_report(insights, visualizations)
        
        # Export to Excel if requested
        if args.export_excel and export_data:
            excel_path = exporter.export_to_excel(export_data, "analysis_results.xlsx")
            print(f"\n✓ All results exported to: {excel_path}")
        
        # Summary
        print("\n" + "=" * 60)
        print("ANALYSIS COMPLETE!")
        print("=" * 60)
        print(f"\n✓ Generated {len(visualizations)} visualizations")
        print(f"✓ Generated summary report: {report_path}")
        print(f"✓ All files saved to: {os.path.abspath(args.output_dir)}")
        print()
        
    except Exception as e:
        print(f"\n❌ Error during analysis: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
