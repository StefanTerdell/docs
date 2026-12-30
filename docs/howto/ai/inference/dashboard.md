---
description: How to access the Cleura AI Inference Dashboard
---
# Accessing the {{brand_ai_inference_dashboard}}

??? note "Invite-only access"
    Access to {{brand_ai}} is currently invite-only.

To log into the [{{brand_ai_inference_dashboard}}](https://{{ai_inference_api_domain}}), you need either a User or an Admin [API key](api-keys.md).
Paste the bearer token of the key into the *Access token* text box, then click *Sign in with token*.

![Logging into the {{brand_ai_inference_dashboard}}](../assets/ai-dashboard-login_light.png#only-light)
![Logging into the {{brand_ai_inference_dashboard}}](../assets/ai-dashboard-login_dark.png#only-dark)

With a User API key, you get access to the [Playground](playground.md).
There, you can select any available model for chat, embeddings, audio transcription, decisions, or reranking.
The dashboard shows the role of a User API key as `ProjectInference`.

![Using the Playground Chat](../assets/ai-dashboard-user-chat_light.png#only-light)
![Using the Playground Chat](../assets/ai-dashboard-user-chat_dark.png#only-dark)

With an Admin API key, you get access to the Dashboard in addition to the Playground.
Using the Dashboard, you can review the available [models](models.md), create [routes](models.md#creating-routes), manage your API keys, and get a detailed overview of [API and token usage](api-token-usage.md).
The dashboard shows the role of an Admin API key as `OrgAdmin`.

![API usage overview](../assets/ai-dashboard-admin-api-usage_light.png#only-light)
![API usage overview](../assets/ai-dashboard-admin-api-usage_dark.png#only-dark)

## Organizations, projects, and plans

Your {{company}} account corresponds to an *organization* in the dashboard.
An organization contains one or more *projects*, and each API key belongs to one of them.
Use the *Project* drop-down menu at the top of the left-hand pane to select the project whose models, API keys, requests, and usage you want to see.

A *plan* defines the models that your organization can use, their prices, and any limits that apply.
To review your plans, click *Plans* in the left-hand pane.
