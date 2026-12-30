---
description: How to review available models, create routes, and view requests
---
# Reviewing available models

??? note "Invite-only access"
    Access to {{brand_ai}} is currently invite-only.

To review all currently available models, log into the [{{brand_ai_inference_dashboard}}](https://{{ai_inference_api_domain}}) with an Admin [API key](api-keys.md).

In the left-hand pane, click *Models*.
A list of every available model appears in the main pane.
Each row shows, among other details, the model's source, capabilities, and price.
If a model is available to you through a plan, the *Ownership* column names that plan.

![List of all currently available models](../assets/dashboard-model-list_light.png#only-light)
![List of all currently available models](../assets/dashboard-model-list_dark.png#only-dark)

To inspect a model, click its name.
The dialog that opens shows the model's capabilities, health, author, and license, the API endpoints that it supports, and its prices.
*Name in requests* is the name that you use for the model in API requests.
From this dialog, you can also click *View requests*, *Try in Playground*, or *View plan*.

![Details of the selected model](../assets/dashboard-model-details_light.png#only-light)
![Details of the selected model](../assets/dashboard-model-details_dark.png#only-dark)

## Creating routes

A route is a name of your own that you can use in API requests instead of a model's name.
If you later want to use a different model, you can change the route and leave your application as it is.
To create a route, click *Routes* in the left-hand pane, then click *Add route* in the top-right corner of the main pane.

![Choosing to add a route](../assets/dashboard-model-routes-1_light.png#only-light)
![Choosing to add a route](../assets/dashboard-model-routes-1_dark.png#only-dark)

The *New route* page opens.
Enter a name in the *Name* text box, then pick the target model from the *Send requests to* drop-down menu.
Click *Create route*.

![Creating a new route to the selected model](../assets/dashboard-model-routes-2_light.png#only-light)
![Creating a new route to the selected model](../assets/dashboard-model-routes-2_dark.png#only-dark)

The page of the new route opens.
To see all routes, click *Routes* in the left-hand pane again.
The new route now appears in the list, with the model you chose in the *Sends requests to* column.
In the example below, the route `my-fav-qwen` sends requests to the model `qwen4-35b-a3b`.

![Current list of all routes](../assets/dashboard-model-routes-3_light.png#only-light)
![Current list of all routes](../assets/dashboard-model-routes-3_dark.png#only-dark)

## Viewing requests

A request is a single call that an application or the Playground made to a model.
To review the requests for a model, click *Requests* in the left-hand pane.
Then, in the main pane, choose the model using the *All models* drop-down menu above the request list.
All matching requests appear, with their status, token counts, cost, and creation time.

![All requests for the selected model](../assets/dashboard-model-requests-1_light.png#only-light)
![All requests for the selected model](../assets/dashboard-model-requests-1_dark.png#only-dark)

To see the details of a request, click the :material-eye: icon in its *Actions* column.
The *Request details* dialog opens, showing the request's ID, status, model, API key, and cost, among other details.

![Viewing details of a specific request](../assets/dashboard-model-requests-2_light.png#only-light)
![Viewing details of a specific request](../assets/dashboard-model-requests-2_dark.png#only-dark)
