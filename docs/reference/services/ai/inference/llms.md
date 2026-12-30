---
description: LLMs currently offered by Cleura AI
include_yaml:
  - data/llms.json
---
# Available models

??? note "Invite-only access"
    Access to {{brand_ai}} is currently invite-only.

{{brand_ai}} currently offers {{llms | length}} models.

| Model | Developed by | Designed for |
|-------|--------------|--------------|
{% for model in llms -%}
| `{{model.name}}` | {% if model.author_link %}[{{model.author}}]({{model.author_link}}){% else %}{{model.author}}{% endif %} | {{model.summary}} |
{% endfor %}
