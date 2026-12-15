require_relative "lib/crawlora/substack/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-substack"
  spec.version = Crawlora::Substack::VERSION
  spec.summary = "Substack API client for Crawlora (19 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Substack API. Access public publications, posts, author profiles, notes, and category leaderboards. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=substack-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-substack", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-substack/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
