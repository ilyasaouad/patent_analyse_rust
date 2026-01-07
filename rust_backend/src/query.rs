use anyhow::Result;
use tiberius::{Client, Row};
use tokio::net::TcpStream;
use tokio_util::compat::Compat;

pub async fn test_connection(client: &mut Client<Compat<TcpStream>>) -> Result<()> {
    let query = "SELECT 1 AS test, 'Connection successful!' AS message";
    let stream = client.query(query, &[]).await?;
    let rows = stream.into_first_result().await?;
    
    println!("✓ Connection test passed!");
    println!("✓ Rows returned: {}", rows.len());
    
    Ok(())
}

pub async fn get_tables(client: &mut Client<Compat<TcpStream>>) -> Result<Vec<String>> {
    let query = "
        SELECT TABLE_NAME 
        FROM INFORMATION_SCHEMA.TABLES 
        WHERE TABLE_TYPE = 'BASE TABLE'
        ORDER BY TABLE_NAME
    ";
    
    let stream = client.query(query, &[]).await?;
    let rows = stream.into_first_result().await?;
    
    let mut tables = Vec::new();
    for row in rows {
        let table_name: &str = row.get(0).unwrap();
        tables.push(table_name.to_string());
    }
    
    println!("✓ Found {} tables", tables.len());
    
    Ok(tables)
}

pub async fn execute_query(
    client: &mut Client<Compat<TcpStream>>, 
    query: &str
) -> Result<Vec<Row>> {
    let stream = client.query(query, &[]).await?;
    let rows = stream.into_first_result().await?;
    
    println!("✓ Query executed successfully. Rows: {}", rows.len());
    
    Ok(rows)
}