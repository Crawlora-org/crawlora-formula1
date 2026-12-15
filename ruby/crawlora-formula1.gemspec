require_relative "lib/crawlora/formula1/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-formula1"
  spec.version = Crawlora::Formula1::VERSION
  spec.summary = "Formula 1 API client for Crawlora (34 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Formula 1 API. Access race calendars, session results, driver and team standings, and fantasy data. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=formula1-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-formula1", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-formula1/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
