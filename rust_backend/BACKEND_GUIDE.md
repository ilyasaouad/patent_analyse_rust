# Rust Backend - Detailed Guide

## 📋 Overview

The Rust backend is responsible for **fast and efficient data extraction** from the patent database. It connects to the database, executes SQL queries, and exports results to CSV.

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────┐
│         Patent Database                     │
│         (PostgreSQL)                        │
└──────────────────┬──────────────────────────┘
                   │
                   │ Connection
                   ↓
          ┌────────────────────┐
          │   db_connect.rs    │
          │  (Connection Pool) │
          └─────────┬──────────┘
                    │
                    │ Pool
                    ↓
          ┌────────────────────┐
          │     query.rs       │
          │  (SQL Execution)   │
          └─────────┬──────────┘
                    │
                    │ Results
                    ↓
          ┌────────────────────┐
          │  get_family_ids.rs │
          │  (Data Processing) │
          └─────────┬──────────┘
                    │
                    │ Processed Data
                    ↓
          ┌────────────────────┐
          │      main.rs       │
          │  (CSV Export)      │
          └─────────┬──────────┘
                    │
                    ↓
          df_family_ids.csv
```

---

## 📁 File Structure

```
rust_backend/
├── src/
│   ├── main.rs                 # Entry point & orchestration
│   ├── db_connect.rs           # Database connection
│   ├── get_family_ids.rs       # Data extraction logic
│   └── query.rs                # SQL query utilities
│
├── Cargo.toml                  # Dependencies & config
├── Cargo.lock                  # Locked dependency versions
├── .env                        # Database credentials (SECRET!)
├── df_family_ids.csv           # Output data file
│
└── target/                     # Compiled binaries
    ├── debug/                  # Debug build
    │   └── rust_backend.exe
    └── release/                # Optimized build
        └── rust_backend.exe
```

---

## 🔍 File Details

### `src/main.rs`

**Purpose**: Application entry point and orchestration

**Key Functions**:
```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    // 1. Load environment variables
    dotenv::dotenv().ok();
    
    // 2. Connect to database
    let pool = db_connect::create_pool().await?;
    
    // 3. Extract family IDs
    let family_ids = get_family_ids::fetch_family_ids(&pool).await?;
    
    // 4. Write to CSV
    write_csv("df_family_ids.csv", &family_ids)?;
    
    println!("✓ Extracted {} family IDs", family_ids.len());
    Ok(())
}
```

**Responsibilities**:
- Initialize application
- Coordinate all components
- Handle errors and logging
- Export data to CSV

---

### `src/db_connect.rs`

**Purpose**: Database connection management

**Key Functions**:
```rust
pub async fn create_pool() -> Result<PgPool, sqlx::Error> {
    // Read database URL from environment
    let database_url = std::env::var("DATABASE_URL")
        .expect("DATABASE_URL must be set in .env");
    
    // Create connection pool
    let pool = PgPoolOptions::new()
        .max_connections(5)
        .connect(&database_url)
        .await?;
    
    Ok(pool)
}
```

**Responsibilities**:
- Read database credentials from `.env`
- Create connection pool (reusable connections)
- Validate connection
- Return pool for queries

**Configuration**:
- Max connections: 5 (adjustable)
- Connection timeout: 30s (default)
- Idle timeout: 10min (default)

---

### `src/get_family_ids.rs`

**Purpose**: Core data extraction logic

**Key Structures**:
```rust
pub struct FamilyId {
    pub docdb_family_id: i64,
}
```

**Key Functions**:
```rust
pub async fn fetch_family_ids(pool: &PgPool) -> Result<Vec<FamilyId>, sqlx::Error> {
    // Define SQL query
    let query = "
        SELECT DISTINCT docdb_family_id
        FROM tls201_appln
        WHERE docdb_family_id IS NOT NULL
        ORDER BY docdb_family_id
    ";
    
    // Execute query
    let results = sqlx::query_as::<_, FamilyId>(query)
        .fetch_all(pool)
        .await?;
    
    Ok(results)
}
```

**Responsibilities**:
- Define SQL queries
- Execute queries against database
- Process and validate results
- Return structured data

**Current Query Logic**:
1. Select distinct family IDs
2. Filter out NULL values
3. Order by family ID
4. Return all results

---

### `src/query.rs`

**Purpose**: SQL query utilities and helpers

**Typical Contents**:
```rust
// Query builders
pub fn build_family_query(filter: Option<&str>) -> String {
    let base = "SELECT docdb_family_id FROM tls201_appln";
    match filter {
        Some(f) => format!("{} WHERE {}", base, f),
        None => base.to_string(),
    }
}

// Query execution helpers
pub async fn execute_query<T>(
    pool: &PgPool,
    query: &str
) -> Result<Vec<T>, sqlx::Error>
where
    T: for<'r> FromRow<'r, PgRow> + Send + Unpin,
{
    sqlx::query_as::<_, T>(query)
        .fetch_all(pool)
        .await
}
```

**Responsibilities**:
- SQL query templates
- Query builders with parameters
- Common query execution patterns
- Result processing utilities

---

### `Cargo.toml`

**Purpose**: Rust project configuration

**Structure**:
```toml
[package]
name = "rust_backend"
version = "0.1.0"
edition = "2021"

[dependencies]
# Async runtime
tokio = { version = "1.35", features = ["full"] }

# Database
sqlx = { version = "0.7", features = ["runtime-tokio-native-tls", "postgres"] }

# CSV writing
csv = "1.3"
serde = { version = "1.0", features = ["derive"] }

# Environment variables
dotenv = "0.15"

[profile.release]
opt-level = 3       # Maximum optimization
lto = true          # Link-time optimization
codegen-units = 1   # Better optimization
```

**Key Dependencies**:
- **tokio**: Async runtime for concurrent operations
- **sqlx**: Type-safe SQL database driver
- **csv**: CSV file writing
- **serde**: Serialization/deserialization
- **dotenv**: Environment variable loading

---

### `.env`

**Purpose**: Store database credentials (NEVER commit to git!)

**Format**:
```env
# Full connection string
DATABASE_URL=postgresql://username:password@host:port/database

# Or individual components
DB_HOST=localhost
DB_PORT=5432
DB_USER=patent_user
DB_PASSWORD=secure_password_here
DB_NAME=patstat
```

**Security Notes**:
- ⚠️ **NEVER** commit this file to version control
- ✅ Add `.env` to `.gitignore`
- ✅ Create `.env.example` without real credentials
- ✅ Use strong passwords
- ✅ Restrict database user permissions

---

### `df_family_ids.csv`

**Purpose**: Output data file

**Format**:
```csv
docdb_family_id
12345678
23456789
34567890
45678901
```

**Characteristics**:
- Plain text CSV format
- Header row with column name
- One family ID per row
- Can be opened in Excel, Python, R, etc.

**Location**: Created in `rust_backend/` directory

---

## 🔄 Data Flow

### Step-by-Step Process

```
1. START
   ↓
2. Load .env file
   - Read DATABASE_URL
   ↓
3. Create connection pool (db_connect.rs)
   - Connect to PostgreSQL
   - Create pool of 5 connections
   ↓
4. Execute SQL query (query.rs)
   - SELECT DISTINCT docdb_family_id FROM tls201_appln
   ↓
5. Fetch results (get_family_ids.rs)
   - Stream results from database
   - Parse into FamilyId structs
   ↓
6. Process data (get_family_ids.rs)
   - Validate data
   - Filter if needed
   ↓
7. Write CSV (main.rs)
   - Open df_family_ids.csv
   - Write header
   - Write each family ID
   ↓
8. Print summary
   - "✓ Extracted N family IDs"
   ↓
9. END
```

---

## 🚀 Usage

### Basic Usage

```bash
cd ~/Desktop/Rust/Patent_analyse/rust_backend

# Run in debug mode (slower, more info)
cargo run

# Run in release mode (faster, optimized)
cargo run --release
```

### First-Time Setup

```bash
# 1. Navigate to backend directory
cd ~/Desktop/Rust/Patent_analyse/rust_backend

# 2. Create .env file
nano .env
# Add your database credentials

# 3. Build project
cargo build --release

# 4. Run extraction
cargo run --release
```

### Development Workflow

```bash
# Check code for errors (fast)
cargo check

# Build without running
cargo build --release

# Run with detailed output
RUST_LOG=debug cargo run

# Clean build artifacts
cargo clean
```

---

## ⚙️ Configuration Options

### Adjust Connection Pool Size

**In `src/db_connect.rs`:**
```rust
let pool = PgPoolOptions::new()
    .max_connections(10)        // Increase from 5 to 10
    .connect_timeout(Duration::from_secs(30))
    .acquire_timeout(Duration::from_secs(30))
    .connect(&database_url)
    .await?;
```

### Add Query Filters

**In `src/get_family_ids.rs`:**
```rust
pub async fn fetch_family_ids(
    pool: &PgPool,
    year_from: Option<i32>
) -> Result<Vec<FamilyId>, sqlx::Error> {
    let query = match year_from {
        Some(year) => format!(
            "SELECT DISTINCT docdb_family_id 
             FROM tls201_appln 
             WHERE appln_filing_year >= {}", 
            year
        ),
        None => "SELECT DISTINCT docdb_family_id FROM tls201_appln".to_string(),
    };
    
    // Execute query...
}
```

### Extract Additional Fields

**Add to struct in `src/get_family_ids.rs`:**
```rust
pub struct PatentData {
    pub docdb_family_id: i64,
    pub appln_id: i64,                  // NEW
    pub appln_filing_date: String,      // NEW
    pub appln_auth: String,             // NEW
}
```

**Update query:**
```rust
let query = "
    SELECT 
        docdb_family_id,
        appln_id,
        appln_filing_date,
        appln_auth
    FROM tls201_appln
    WHERE docdb_family_id IS NOT NULL
";
```

**CSV will automatically include all fields!**

---

## 🐛 Troubleshooting

### Problem: "DATABASE_URL not set"
```bash
# Check .env file exists
ls -la .env

# Check contents (be careful - contains password!)
cat .env

# Make sure it has DATABASE_URL=...
```

### Problem: "Failed to connect to database"
```bash
# Test connection manually
psql -h your_host -U your_user -d your_database

# Check firewall allows connection
telnet your_host 5432

# Verify credentials in .env are correct
```

### Problem: Compilation errors
```bash
# Update Rust
rustup update

# Clean and rebuild
cargo clean
cargo build --release

# Check for missing dependencies
cargo check
```

### Problem: Slow query execution
```bash
# Add indexes to database
CREATE INDEX idx_docdb_family_id ON tls201_appln(docdb_family_id);

# Limit result set during testing
# In get_family_ids.rs, add LIMIT:
let query = "... LIMIT 1000";

# Use release mode (much faster)
cargo run --release  # not just `cargo run`
```

### Problem: Out of memory
```bash
# Use streaming instead of fetch_all
let mut rows = sqlx::query_as::<_, FamilyId>(query)
    .fetch(pool);

while let Some(row) = rows.try_next().await? {
    // Process one row at a time
}
```

---

## 📊 Performance Tips

### 1. Always Use Release Mode
```bash
# Debug mode (slow)
cargo run

# Release mode (10-100x faster!)
cargo run --release
```

### 2. Use Connection Pooling
```rust
// Good - reuse connections
let pool = create_pool().await?;
for _ in 0..100 {
    query_database(&pool).await?;
}

// Bad - new connection each time
for _ in 0..100 {
    let pool = create_pool().await?;
    query_database(&pool).await?;
}
```

### 3. Batch Processing
```rust
// Process in chunks of 10,000
let query = "SELECT * FROM tls201_appln LIMIT 10000 OFFSET ?";
```

### 4. Database Indexes
```sql
-- Add indexes on frequently queried columns
CREATE INDEX idx_family_id ON tls201_appln(docdb_family_id);
CREATE INDEX idx_filing_date ON tls201_appln(appln_filing_date);
```

---

## 🔐 Security Best Practices

### 1. Environment Variables
```bash
# Never hardcode credentials
❌ let password = "mypassword123";

# Always use .env
✅ let password = env::var("DB_PASSWORD")?;
```

### 2. Git Ignore
```gitignore
# In .gitignore
.env
*.csv
target/
```

### 3. Least Privilege Database User
```sql
-- Create limited user for application
CREATE USER rust_app WITH PASSWORD 'secure_password';

-- Grant only SELECT permission
GRANT SELECT ON tls201_appln TO rust_app;

-- No INSERT, UPDATE, DELETE permissions!
```

### 4. Connection Security
```env
# Use SSL connections in production
DATABASE_URL=postgresql://user:pass@host:5432/db?sslmode=require
```

---

## 📈 Extending the Backend

### Add Command-Line Arguments
```rust
use clap::Parser;

#[derive(Parser)]
struct Args {
    /// Output file path
    #[arg(short, long, default_value = "df_family_ids.csv")]
    output: String,
    
    /// Filter by year
    #[arg(short, long)]
    year: Option<i32>,
}

fn main() {
    let args = Args::parse();
    // Use args.output and args.year
}
```

### Add Logging
```rust
use tracing::{info, error, debug};

#[tokio::main]
async fn main() -> Result<()> {
    tracing_subscriber::fmt::init();
    
    info!("Starting data extraction");
    let results = fetch_data().await?;
    info!("Extracted {} records", results.len());
    
    Ok(())
}
```

### Add Progress Bar
```rust
use indicatif::ProgressBar;

let pb = ProgressBar::new(total as u64);
for item in items {
    process(item);
    pb.inc(1);
}
pb.finish_with_message("Done!");
```

---

## 📚 Additional Resources

- **Rust Book**: https://doc.rust-lang.org/book/
- **sqlx Documentation**: https://docs.rs/sqlx/
- **Tokio Guide**: https://tokio.rs/tokio/tutorial
- **CSV crate**: https://docs.rs/csv/

---

## ✅ Quick Command Reference

```bash
# Build & Run
cargo check              # Check for errors (fast)
cargo build             # Build debug version
cargo build --release   # Build optimized version
cargo run               # Build and run debug
cargo run --release     # Build and run release

# Maintenance
cargo clean             # Remove build artifacts
cargo update            # Update dependencies
cargo test              # Run tests

# Inspection
cargo tree              # Show dependency tree
cargo doc --open        # Generate and open docs
```

---

**🎉 Rust Backend Guide Complete!**

For Python frontend details, see `python_frontend/FRONTEND_GUIDE.md`
