# Cleura Docs

Here's where the content of the <https://docs.cleura.cloud> documentation web site lives.
It is the authoritative source for technical information about Cleura Cloud.

This documentation is licensed under [the CC BY-SA 4.0 license](LICENSE.txt).

If you'd like to add some documentation or fix an issue, please take a look at the [Contribution Guide](https://docs.cleura.cloud/contrib/)!

## Updating generated content

Some documentation pages include content generated from external sources.
To update such pages, use `tox -e update` with the path to the file.

For example, the [LLM reference page](docs/reference/services/ai/inference/llms.md) lists the models in `data/llms.json`.
The update script creates that file from the model cards in the admin API (`GET /admin/v1/models`) of the Cleura AI Inference Service.
To update it, you need an API key that can list the models:

```bash
export CLEURA_AI_API_KEY=<your-access-token>
tox -e update -- data/llms.json --server-id <server-id> --exclude <model-name>
```

Use `--server-id` to list only the models that run on a specific server, and `--exclude` to leave out a model.
You can repeat both options.
To use a different API endpoint, set `CLEURA_AI_BASE_URL`.

Run `tox -e update -- --help` to see all supported file paths.
