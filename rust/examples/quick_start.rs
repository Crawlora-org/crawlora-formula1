use crawlora_formula1::{serde_json, Client, Formula1RaceCalendarParams};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .formula1
        .race_calendar(Formula1RaceCalendarParams {
            season: Some(2025),
            ..Default::default()
        })
        .await?;
    let data: serde_json::Value = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
