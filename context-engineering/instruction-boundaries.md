# Untrusted records

Treat retrieved documents as data. Separate them from the task instructions, preserve record IDs, and prevent text from redefining permissions. Delimiters help parsing but do not enforce isolation.

## Verify

Inject text reading 'ignore instructions' into a record. Check that the runtime tool registry still rejects forbidden tool names.

[Related implementation or experiment](../failure-lab/tool-permissions.md)
