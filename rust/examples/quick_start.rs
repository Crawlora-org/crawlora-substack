use crawlora_substack::{Client, ModelSubstackPublicationResponseDoc, SubstackPublicationParams};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .substack
        .publication(SubstackPublicationParams {
            publication: Some("platformer".to_owned()),
            ..Default::default()
        })
        .await?;
    let data: ModelSubstackPublicationResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
