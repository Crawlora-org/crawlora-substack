require "json"
require "net/http"
require "uri"

module Crawlora
  module Substack
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"substack-categories": {"bodyParam": null, "bodyRequired": false, "id": "substack-categories", "method": "GET", "params": [], "path": "/substack/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "substack-category": {"bodyParam": null, "bodyRequired": false, "id": "substack-category", "method": "GET", "params": [{"description": "Category id from /substack/categories. Numeric for 32 categories, or the string podcast.", "in": "query", "name": "category_id", "required": true, "type": "string", "x-example": "4"}, {"default": "paid", "description": "Ranking to read", "enum": ["paid", "free"], "in": "query", "name": "type", "type": "string"}, {"default": 0, "description": "Zero-based page, 0-26", "in": "query", "name": "page", "type": "integer"}], "path": "/substack/category", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category_id", "required": true, "type": "string"}, {"enum": ["paid", "free"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "substack-explore": {"bodyParam": null, "bodyRequired": false, "id": "substack-explore", "method": "GET", "params": [{"default": "explore", "description": "Explore tab id from the tabs endpoint with surface=explore", "in": "query", "name": "tab", "type": "string", "x-example": "explore"}, {"default": "base", "description": "Tab type", "enum": ["base", "secondary", "category"], "in": "query", "name": "type", "type": "string"}, {"description": "Opaque cursor from a previous response's next_cursor", "in": "query", "name": "cursor", "type": "string"}], "path": "/substack/explore", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "tab", "type": "string"}, {"enum": ["base", "secondary", "category"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "substack-leaderboard": {"bodyParam": null, "bodyRequired": false, "id": "substack-leaderboard", "method": "GET", "params": [{"description": "Category id from /substack/categories with in_leaderboard true. Numeric, or the string ids podcast or bestseller.", "in": "query", "name": "category_id", "required": true, "type": "string", "x-example": "96"}, {"default": "trending", "description": "Ranking to read", "enum": ["trending", "paid", "all"], "in": "query", "name": "type", "type": "string"}, {"default": 0, "description": "Zero-based page, 0-25", "in": "query", "name": "page", "type": "integer"}], "path": "/substack/leaderboard", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category_id", "required": true, "type": "string"}, {"enum": ["trending", "paid", "all"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "substack-note": {"bodyParam": null, "bodyRequired": false, "id": "substack-note", "method": "GET", "params": [{"description": "Numeric Note id", "in": "query", "name": "note_id", "required": true, "type": "integer", "x-example": 316240438}], "path": "/substack/note", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "note_id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "substack-note-replies": {"bodyParam": null, "bodyRequired": false, "id": "substack-note-replies", "method": "GET", "params": [{"description": "Numeric Note id", "in": "query", "name": "note_id", "required": true, "type": "integer", "x-example": 316240438}, {"description": "Opaque cursor from a previous response's next_cursor", "in": "query", "name": "cursor", "type": "string"}], "path": "/substack/note/replies", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "note_id", "required": true, "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "substack-note-restacks": {"bodyParam": null, "bodyRequired": false, "id": "substack-note-restacks", "method": "GET", "params": [{"description": "Numeric Note id", "in": "query", "name": "note_id", "required": true, "type": "integer", "x-example": 316240438}, {"description": "Opaque cursor from a previous response's next_cursor", "in": "query", "name": "cursor", "type": "string"}], "path": "/substack/note/restacks", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "note_id", "required": true, "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "substack-notes": {"bodyParam": null, "bodyRequired": false, "id": "substack-notes", "method": "GET", "params": [{"default": "for-you", "description": "Feed tab id from the Notes feed tabs endpoint", "in": "query", "name": "tab", "type": "string", "x-example": "for-you"}, {"default": "base", "description": "Tab type from the Notes feed tabs endpoint", "enum": ["base", "secondary", "category"], "in": "query", "name": "type", "type": "string"}, {"description": "Opaque cursor from a previous response's next_cursor", "in": "query", "name": "cursor", "type": "string"}], "path": "/substack/notes", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "tab", "type": "string"}, {"enum": ["base", "secondary", "category"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "substack-notes-tabs": {"bodyParam": null, "bodyRequired": false, "id": "substack-notes-tabs", "method": "GET", "params": [{"default": "feed", "description": "Which surface's tabs to list", "enum": ["feed", "explore"], "in": "query", "name": "surface", "type": "string"}], "path": "/substack/notes/tabs", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["feed", "explore"], "in": "query", "name": "surface", "type": "string"}], "security": ["ApiKeyAuth"]}, "substack-post": {"bodyParam": null, "bodyRequired": false, "id": "substack-post", "method": "GET", "params": [{"description": "Publication subdomain or custom domain", "in": "query", "name": "publication", "required": true, "type": "string", "x-example": "semianalysis"}, {"description": "Post slug, the trailing path segment of the post URL", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "koreas-trillion-dollar-sovereign"}], "path": "/substack/post", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "publication", "required": true, "type": "string"}, {"in": "query", "name": "slug", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "substack-publication": {"bodyParam": null, "bodyRequired": false, "id": "substack-publication", "method": "GET", "params": [{"description": "Publication subdomain or custom domain. Provide this or publication_id.", "in": "query", "name": "publication", "type": "string", "x-example": "semianalysis"}, {"description": "Numeric publication id. Cheaper than resolving by name. Provide this or publication.", "in": "query", "name": "publication_id", "type": "integer", "x-example": 6349492}], "path": "/substack/publication", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "publication", "type": "string"}, {"in": "query", "name": "publication_id", "type": "integer"}], "security": ["ApiKeyAuth"]}, "substack-publication-contributors": {"bodyParam": null, "bodyRequired": false, "id": "substack-publication-contributors", "method": "GET", "params": [{"description": "Publication subdomain or custom domain", "in": "query", "name": "publication", "required": true, "type": "string", "x-example": "www.thefp.com"}, {"default": 0, "description": "Zero-based page", "in": "query", "name": "page", "type": "integer"}], "path": "/substack/publication/contributors", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "publication", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "substack-publication-posts": {"bodyParam": null, "bodyRequired": false, "id": "substack-publication-posts", "method": "GET", "params": [{"description": "Publication subdomain or custom domain", "in": "query", "name": "publication", "required": true, "type": "string", "x-example": "semianalysis"}, {"description": "Full-text filter over the publication's own posts", "in": "query", "name": "search", "type": "string", "x-example": "nvidia"}, {"default": "new", "description": "Archive ordering", "enum": ["new", "top", "community"], "in": "query", "name": "sort", "type": "string"}, {"default": 0, "description": "Zero-based row offset. offset plus limit must not exceed 160 rows.", "in": "query", "name": "offset", "type": "integer"}, {"default": 12, "description": "Rows per page, 1-50. The requested offset-plus-limit window is capped at 160 rows.", "in": "query", "name": "limit", "type": "integer"}], "path": "/substack/publication/posts", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "publication", "required": true, "type": "string"}, {"in": "query", "name": "search", "type": "string"}, {"enum": ["new", "top", "community"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "offset", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "substack-publication-recommendations": {"bodyParam": null, "bodyRequired": false, "id": "substack-publication-recommendations", "method": "GET", "params": [{"description": "Numeric publication id", "in": "query", "name": "publication_id", "required": true, "type": "integer", "x-example": 6349492}], "path": "/substack/publication/recommendations", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "publication_id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "substack-search": {"bodyParam": null, "bodyRequired": false, "id": "substack-search", "method": "GET", "params": [{"description": "Search text", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "artificial intelligence"}, {"default": 0, "description": "Zero-based page, 20 posts per page", "in": "query", "name": "page", "type": "integer"}, {"description": "Numeric publication id whose own matching posts are returned in focused_posts", "in": "query", "name": "focus_publication_id", "type": "integer", "x-example": 6349492}, {"description": "Cap on focused_posts, 1-20. Requires focus_publication_id.", "in": "query", "name": "focus_limit", "type": "integer"}], "path": "/substack/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "focus_publication_id", "type": "integer"}, {"in": "query", "name": "focus_limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "substack-user": {"bodyParam": null, "bodyRequired": false, "id": "substack-user", "method": "GET", "params": [{"description": "Substack profile handle", "in": "query", "name": "handle", "required": true, "type": "string", "x-example": "pragmaticengineer"}], "path": "/substack/user", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "handle", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "substack-user-activity": {"bodyParam": null, "bodyRequired": false, "id": "substack-user-activity", "method": "GET", "params": [{"description": "Numeric user id from the user endpoint", "in": "query", "name": "user_id", "required": true, "type": "integer", "x-example": 49731969}, {"description": "Comma-separated activity kinds: note, post, like, replies, restack", "in": "query", "name": "types", "type": "string", "x-example": "note,post"}, {"description": "Opaque cursor from a previous response's next_cursor", "in": "query", "name": "cursor", "type": "string"}], "path": "/substack/user/activity", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "user_id", "required": true, "type": "integer"}, {"in": "query", "name": "types", "type": "string"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "substack-user-connections": {"bodyParam": null, "bodyRequired": false, "id": "substack-user-connections", "method": "GET", "params": [{"description": "Numeric user id from /substack/user", "in": "query", "name": "user_id", "required": true, "type": "integer", "x-example": 49731969}, {"default": "followers", "description": "Which list to read", "enum": ["followers", "following", "subscribers"], "in": "query", "name": "list", "type": "string"}], "path": "/substack/user/connections", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "user_id", "required": true, "type": "integer"}, {"enum": ["followers", "following", "subscribers"], "in": "query", "name": "list", "type": "string"}], "security": ["ApiKeyAuth"]}, "substack-user-search": {"bodyParam": null, "bodyRequired": false, "id": "substack-user-search", "method": "GET", "params": [{"description": "Search text matched against profile names and handles", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "pragmatic engineer"}, {"default": 0, "description": "Zero-based page", "in": "query", "name": "page", "type": "integer"}], "path": "/substack/user/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["substack-categories", "substack-category", "substack-explore", "substack-leaderboard", "substack-note", "substack-note-replies", "substack-note-restacks", "substack-notes", "substack-notes-tabs", "substack-post", "substack-publication", "substack-publication-contributors", "substack-publication-posts", "substack-publication-recommendations", "substack-search", "substack-user", "substack-user-activity", "substack-user-connections", "substack-user-search"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-substack-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('substack-categories', params, response_type: response_type)
      end
      define_method('category') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('substack-category', params, response_type: response_type)
      end
      define_method('explore') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('substack-explore', params, response_type: response_type)
      end
      define_method('leaderboard') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('substack-leaderboard', params, response_type: response_type)
      end
      define_method('note') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('substack-note', params, response_type: response_type)
      end
      define_method('note_replies') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('substack-note-replies', params, response_type: response_type)
      end
      define_method('note_restacks') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('substack-note-restacks', params, response_type: response_type)
      end
      define_method('notes') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('substack-notes', params, response_type: response_type)
      end
      define_method('notes_tabs') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('substack-notes-tabs', params, response_type: response_type)
      end
      define_method('post') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('substack-post', params, response_type: response_type)
      end
      define_method('publication') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('substack-publication', params, response_type: response_type)
      end
      define_method('publication_contributors') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('substack-publication-contributors', params, response_type: response_type)
      end
      define_method('publication_posts') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('substack-publication-posts', params, response_type: response_type)
      end
      define_method('publication_recommendations') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('substack-publication-recommendations', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('substack-search', params, response_type: response_type)
      end
      define_method('user') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('substack-user', params, response_type: response_type)
      end
      define_method('user_activity') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('substack-user-activity', params, response_type: response_type)
      end
      define_method('user_connections') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('substack-user-connections', params, response_type: response_type)
      end
      define_method('user_search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('substack-user-search', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
