mod db_connect;
mod query;
mod get_family_ids;

use anyhow::Result;
use dotenv::dotenv;
use get_family_ids::{FamilyIdQuery, get_family_ids, save_to_csv};
use clap::Parser;

/// Patent Family ID Extraction Tool
#[derive(Parser, Debug)]
#[command(author, version, about, long_about = None)]
struct Args {
    /// Country code (2-letter ISO code, e.g., NO, US, DE)
    #[arg(short, long, default_value = "NO")]
    country: String,

    /// Start year for filtering (e.g., 2020)
    #[arg(short, long, default_value_t = 2020)]
    start_year: i32,

    /// End year for filtering (e.g., 2023)
    #[arg(short, long, default_value_t = 2023)]
    end_year: i32,

    /// Output CSV filename
    #[arg(short, long, default_value = "df_family_ids.csv")]
    output: String,
}

#[tokio::main]
async fn main() -> Result<()> {
    // Parse command-line arguments
    let args = Args::parse();
    
    // Load environment variables
    dotenv().ok();
    
    println!("=== Patent Family ID Extraction ===\n");
    println!("Parameters:");
    println!("  Country: {}", args.country);
    println!("  Years: {} - {}", args.start_year, args.end_year);
    println!("  Output: {}\n", args.output);
    
    // Connect to database
    println!("Connecting to Patstat database...");
    let mut client = db_connect::connect().await?;
    println!("✓ Database connection established!\n");
    
    // Create query parameters with validation
    let params = FamilyIdQuery::new(args.country, args.start_year, args.end_year)?;
    
    // Get family IDs
    println!("--- Fetching Family IDs ---");
    let df_family_ids = get_family_ids(&mut client, params).await?;
    
    println!("\nDataFrame preview (first 5 rows):");
    println!("{}", df_family_ids.head(Some(5)));
    
    // Save to CSV
    println!("\n--- Saving Results ---");
    save_to_csv(&df_family_ids, &args.output)?;
    
    println!("\n=== Extraction Complete! ===");
    println!("Total unique families: {}", &df_family_ids.height());
    println!("Results saved to: {}", args.output);
    
    Ok(())
}