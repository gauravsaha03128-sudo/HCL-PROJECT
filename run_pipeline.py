from src import generate_data, clean_data, load_sql, analysis_charts

if __name__ == "__main__":
    print("[1/4] Generating reproducible raw dataset...")
    generate_data.main()
    print("[2/4] Cleaning and validating data...")
    clean_data.main()
    print("[3/4] Building SQLite database and running SQL...")
    load_sql.main()
    print("[4/4] Calculating KPIs and generating charts...")
    analysis_charts.main()
    print("\\nPipeline complete. Start dashboard with: streamlit run app/streamlit_app.py")
