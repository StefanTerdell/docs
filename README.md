# Cleura Docs

Here's where the content of the <https://docs.cleura.cloud> documentation web site lives.
It is the authoritative source for technical information about Cleura Cloud.

This documentation is licensed under [the CC BY-SA 4.0 license](LICENSE.txt).

If you'd like to add some documentation or fix an issue, please take a look at the [Contribution Guide](https://docs.cleura.cloud/contrib/)!

## Updating generated content

Some documentation pages include content generated from external sources.
To update such pages, use `tox -e update` with the path to the file.

For example, the [LLM reference page](docs/reference/services/ai/inference/llms.md) lists the models in `data/llms.json`.
The update script creates that file from the model cards in the OpenAI-compatible models API (`GET /v1/models`) of the Cleura AI Inference Service.
The API lists the models that your API key can access, so use an API key that is limited to the models to publish:

```bash
export OPENAI_API_KEY=<your-api-key>
tox -e update -- data/llms.json
```

The script leaves out deprecated models, which are those that the API returns with a `shutdown_date`.
To leave out any other model that the API key can access, add `--exclude <model-name>`.
You can repeat this option.
To use a different API endpoint, set `OPENAI_API_BASE_URL`, including the `/v1` suffix (the default is `https://inference.cleura.cloud/v1`).

Run `tox -e update -- --help` to see all supported file paths.
