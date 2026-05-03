# Importing Knowledge Graph API into watsonx Orchestrate

This guide explains how to import the Knowledge Graph API into watsonx Orchestrate as a custom tool.

## Prerequisites

- Access to watsonx Orchestrate
- Knowledge Graph API running (http://localhost:3001)
- OpenAPI specification file (openapi.json)

## Step 1: Access the OpenAPI Specification

The API provides an OpenAPI 3.0 specification at:

```
http://localhost:3001/openapi.json
```

You can also find the file locally at:
```
api/openapi.json
```

## Step 2: Import into watsonx Orchestrate

### Option A: Import via URL (if accessible)

1. Log in to watsonx Orchestrate
2. Navigate to **Skills** or **Tools**
3. Click **Add Custom Tool** or **Import API**
4. Select **OpenAPI Specification**
5. Enter the URL: `http://localhost:3001/openapi.json`
6. Click **Import**

### Option B: Import via File Upload

1. Log in to watsonx Orchestrate
2. Navigate to **Skills** or **Tools**
3. Click **Add Custom Tool** or **Import API**
4. Select **Upload OpenAPI File**
5. Upload the `api/openapi.json` file
6. Click **Import**

## Step 3: Configure the Tool

After import, configure the following:

### Base URL
```
http://localhost:3001
```

**Note:** For production, replace with your deployed API URL.

### Authentication
Currently, the API has no authentication. If you add authentication later:
- Type: API Key, Bearer Token, or OAuth2
- Configure credentials in watsonx Orchestrate

### Tool Name
```
Knowledge Graph Query Tool
```

### Description
```
Query personal knowledge graph to retrieve concepts, frameworks, and decision patterns from markdown notes.
```

## Step 4: Available Operations

Once imported, watsonx Orchestrate will expose these operations:

### 1. Get Health Status
- **Operation ID**: `getHealth`
- **Purpose**: Check if the API is running
- **Use Case**: Verify connectivity before querying

### 2. Query Nodes
- **Operation ID**: `queryNodes`
- **Purpose**: Search and filter knowledge graph nodes
- **Parameters**:
  - `type` (optional): Filter by node type (concept, framework, decision, etc.)
  - `keyword` (optional): Search keyword
- **Use Case**: Find relevant concepts or frameworks

### 3. Get Full Graph
- **Operation ID**: `getGraph`
- **Purpose**: Retrieve complete knowledge graph
- **Use Case**: Get all nodes and relationships for analysis

### 4. Trigger Ingestion
- **Operation ID**: `triggerIngestion`
- **Purpose**: Process new markdown files
- **Use Case**: Update knowledge graph with new notes

## Step 5: Test the Integration

### Test Query 1: Search for Frameworks
```
Operation: queryNodes
Parameters:
  - type: "framework"
  - keyword: "decision"
```

Expected: Returns decision-making frameworks

### Test Query 2: Get All Concepts
```
Operation: queryNodes
Parameters:
  - type: "concept"
```

Expected: Returns all concept nodes

### Test Query 3: Keyword Search
```
Operation: queryNodes
Parameters:
  - keyword: "thinking"
```

Expected: Returns nodes containing "thinking"

## Step 6: Create Orchestrate Skills

### Example Skill 1: Find Relevant Framework
```yaml
Name: Find Decision Framework
Description: Find frameworks related to decision-making
Steps:
  1. Call queryNodes with type="framework" and keyword="decision"
  2. Return top 3 results with names and descriptions
```

### Example Skill 2: Search Knowledge Base
```yaml
Name: Search Knowledge Base
Description: Search across all knowledge for a topic
Steps:
  1. Call queryNodes with user-provided keyword
  2. Group results by type
  3. Summarize findings
```

### Example Skill 3: Get Related Concepts
```yaml
Name: Get Related Concepts
Description: Find concepts related to a topic
Steps:
  1. Call queryNodes with keyword
  2. Extract related concepts from results
  3. Call queryNodes again for each related concept
  4. Build concept map
```

## Step 7: Use in Conversations

Once configured, you can use the tool in watsonx Orchestrate conversations:

**User**: "What frameworks do I have for decision-making?"

**Orchestrate**: 
1. Calls `queryNodes` with type="framework" and keyword="decision"
2. Returns: "You have 3 decision-making frameworks:
   - First Principles Thinking
   - Value Equation
   - [Other frameworks]"

**User**: "Tell me more about First Principles Thinking"

**Orchestrate**:
1. Calls `queryNodes` with keyword="First Principles Thinking"
2. Returns detailed information from the node

## Advanced Configuration

### Custom Prompts

Configure how watsonx Orchestrate interprets results:

```
When querying the knowledge graph:
1. Always check node type to provide context
2. Include source file information
3. Mention related tags
4. Suggest related concepts from the same source
```

### Error Handling

Configure fallback behavior:
- If API is unavailable: "Knowledge graph is currently unavailable"
- If no results found: "No matching concepts found. Try different keywords."
- If query fails: "Unable to search knowledge graph. Please try again."

### Rate Limiting

If you add rate limiting to the API:
- Configure retry logic in watsonx Orchestrate
- Set appropriate timeout values
- Handle 429 (Too Many Requests) responses

## Production Deployment

### Before Production:

1. **Deploy API to Cloud**
   - Use a cloud provider (AWS, Azure, GCP)
   - Get a public URL (e.g., https://api.yourdomain.com)
   - Update OpenAPI spec with production URL

2. **Add Authentication**
   - Implement API key or OAuth2
   - Update OpenAPI spec with security schemes
   - Configure credentials in watsonx Orchestrate

3. **Enable HTTPS**
   - Get SSL certificate
   - Configure HTTPS in Express
   - Update all URLs to use https://

4. **Update OpenAPI Spec**
   ```json
   {
     "servers": [
       {
         "url": "https://api.yourdomain.com",
         "description": "Production server"
       }
     ]
   }
   ```

5. **Re-import to watsonx Orchestrate**
   - Import updated OpenAPI spec
   - Configure production credentials
   - Test all operations

## Monitoring

Track usage in watsonx Orchestrate:
- Number of API calls
- Most used operations
- Error rates
- Response times

## Troubleshooting

### Issue: Import Fails
**Solution**: Validate OpenAPI spec at https://editor.swagger.io

### Issue: Operations Not Available
**Solution**: Check that all operations have unique operationId values

### Issue: Authentication Errors
**Solution**: Verify credentials are correctly configured in watsonx Orchestrate

### Issue: Timeout Errors
**Solution**: Increase timeout settings or optimize API response time

## Support

For issues:
1. Check API health: `curl http://localhost:3001/health`
2. Verify OpenAPI spec: `curl http://localhost:3001/openapi.json`
3. Review API logs in terminal
4. Check watsonx Orchestrate integration logs

## Next Steps

1. Import the API into watsonx Orchestrate
2. Test basic operations
3. Create custom skills
4. Deploy to production
5. Monitor usage and optimize

---

**Ready to empower watsonx agents with your personal knowledge graph!** 🚀