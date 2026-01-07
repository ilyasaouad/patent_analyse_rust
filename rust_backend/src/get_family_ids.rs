use anyhow::{Result, bail};
use tiberius::{Client, Row};
use tokio::net::TcpStream;
use tokio_util::compat::Compat;
use polars::prelude::*;
use polars::io::csv::CsvWriter;
 
pub struct FamilyIdQuery {
    pub country_code: String,
    pub start_year: i32,
    pub end_year: i32,
}

impl FamilyIdQuery {
    pub fn new(country_code: String, start_year: i32, end_year: i32) -> Result<Self> {
        if country_code.len() != 2 || !country_code.chars().all(|c| c.is_alphabetic()) {
            bail!("Country code must be a 2-letter string (e.g., 'NO').");
        }

        if start_year < 1900 || start_year > 2025 {
            bail!("Start year must be between 1900 and 2025.");
        }

        if end_year < start_year || end_year > 2025 {
            bail!("End year must be >= start year and <= 2025.");
        }

        Ok(Self {
            country_code: country_code.to_uppercase(),
            start_year,
            end_year,
        })
    }
}

const QUERY_FAMILY_ID: &str = r#"
    SELECT DISTINCT
        t201.docdb_family_id
    FROM tls201_appln t201
    INNER JOIN tls207_pers_appln t207
        ON t201.appln_id = t207.appln_id
    INNER JOIN tls206_person t206
        ON t207.person_id = t206.person_id
    WHERE t206.person_ctry_code = @P1
      AND t201.appln_filing_year BETWEEN @P2 AND @P3
    ORDER BY t201.docdb_family_id
"#;

pub async fn get_family_ids(
    client: &mut Client<Compat<TcpStream>>,
    params: FamilyIdQuery,
) -> Result<DataFrame> {
    println!(
        "Fetching family IDs for country: {}, years: {}-{}",
        params.country_code, params.start_year, params.end_year
    );

    let rows: Vec<Row> = client
        .query(
            QUERY_FAMILY_ID,
            &[
                &params.country_code,
                &params.start_year,
                &params.end_year,
            ],
        )
        .await?
        .into_first_result()
        .await?;

    println!("✓ Retrieved {} rows", rows.len());

    let mut docdb_family_ids: Vec<i32> = Vec::with_capacity(rows.len());

    for row in rows {
        let family_id: i32 = row
            .get::<i32, _>("docdb_family_id")
            .unwrap_or(0);

        docdb_family_ids.push(family_id);
    }

    let df = DataFrame::new(vec![
        Series::new("docdb_family_id".into(), docdb_family_ids),
    ])?;

    println!("✓ Created DataFrame with {} rows", df.height());

    Ok(df)
}

pub fn save_to_csv(df: &DataFrame, filename: &str) -> Result<()> {
    let mut file = std::fs::File::create(filename)?;
    CsvWriter::new(&mut file)
        .include_header(true)
        .with_separator(b',')
        .finish(&mut df.clone())?;
    println!("✓ Saved to CSV: {}", filename);
    Ok(())
}

