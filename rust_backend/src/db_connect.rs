use anyhow::Result;
use anyhow::Context;
use std::env;
use tiberius::{Client, Config, AuthMethod};
use tokio::net::TcpStream;
use tokio_util::compat::TokioAsyncWriteCompatExt;

pub async fn connect() -> Result<Client<tokio_util::compat::Compat<TcpStream>>> {
    // Read environment variables
    let host = env::var("DB_HOST")
    .context("Missing required environment variable: DB_HOST")?;

    let database = env::var("DB_DATABASE")
    .context("Missing required environment variable: DB_DATABASE")?;

    let username = env::var("DB_USERNAME")
    .context("Missing required environment variable: DB_USERNAME")?;

    let password = env::var("DB_PASSWORD")
    .context("Missing required environment variable: DB_PASSWORD")?;
    
    println!("Connecting to server: {}", host);
    println!("Database: {}", database);
    
    // Configure connection
    let mut config = Config::new();
    config.host(&host);
    config.database(&database);
    config.authentication(AuthMethod::sql_server(&username, &password));
    config.trust_cert(); // For development; use proper cert validation in production
    
    // Create TCP connection
    let tcp = TcpStream::connect(config.get_addr()).await?;
    tcp.set_nodelay(true)?;
    
    // Create SQL Server client
    let client = Client::connect(config, tcp.compat_write()).await?;
    
    Ok(client)
}