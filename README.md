# Plane Python SDK

The official Python SDK for the [Plane](https://plane.so) API. It works with Plane Cloud and self-hosted
instances, and every request and response is a typed Pydantic model.

## Installation

Requires Python 3.10 or later.

```bash
pip install plane-sdk
```

## Setup

1. Create an API key in Plane under **Profile Settings → Personal Access Tokens**. The
   [authentication guide](https://developers.plane.so/api-reference/v2/authentication#api-key) has the steps.
2. Keep the key out of your code:

   ```bash
   export PLANE_API_KEY="your-api-key"
   ```

3. Create a client and make a call. Your workspace slug is the first path segment of your Plane URL
   (`https://app.plane.so/<workspace-slug>/`).

   ```python
   import os

   from plane import PlaneClient
   from plane.models.projects import CreateProject

   client = PlaneClient(base_url="https://api.plane.so", api_key=os.environ["PLANE_API_KEY"])

   projects = client.projects.list("my-workspace")
   print([project.name for project in projects.results])

   created = client.projects.create(
       "my-workspace", CreateProject(name="My Project", identifier="MYPROJ")
   )
   print(created.id)
   ```

### Self-hosted instances and OAuth

`base_url` is the origin of the Plane API, without `/api/v1`. For a self-hosted instance, pass its origin. An
OAuth app passes `access_token` instead of `api_key`. Pass exactly one of the two: the client raises
`ConfigurationError` for both or neither.

```python
import os

from plane import PlaneClient

client = PlaneClient(
    base_url="https://plane.example.com",
    access_token=os.environ["PLANE_ACCESS_TOKEN"],
)

me = client.users.get_me()
print(me.email)
```

`OAuthClient` runs the OAuth 2.0 flows that issue those tokens. See
[examples/oauth_example.py](https://github.com/makeplane/plane-python-sdk/blob/main/examples/oauth_example.py).

### API v2

The v2 API is on the same client, as `client.v2`. Path ids come first, in URL order.

```python
states = client.v2.workspaces.projects.states.list("my-workspace", "ENG")
print([state.name for state in states.data])
```

## Documentation

The full documentation is on [developers.plane.so](https://developers.plane.so/dev-tools/python-sdk).

| Guide                                                                               | What it covers                                                       |
| ----------------------------------------------------------------------------------- | -------------------------------------------------------------------- |
| [Getting started](https://developers.plane.so/dev-tools/python-sdk)                 | Installation and a first request                                     |
| [Authentication](https://developers.plane.so/dev-tools/python-sdk/authentication)   | API keys, OAuth tokens and self-hosted base URLs                     |
| [API v1](https://developers.plane.so/dev-tools/python-sdk/api-v1)                   | The resources on the client, such as projects, work items and cycles |
| [API v2](https://developers.plane.so/dev-tools/python-sdk/api-v2)                   | The flat path, loaded rows, field projection, pagination and lookups |
| [Errors](https://developers.plane.so/dev-tools/python-sdk/errors)                   | The error classes and when each one is raised                        |
| [REST API reference](https://developers.plane.so/api-reference/v2/introduction)     | Every endpoint the SDK calls                                         |
| [Build a Plane app](https://developers.plane.so/dev-tools/build-plane-app/overview) | OAuth apps, webhooks, and agents                                     |

Runnable scripts are in [examples/](https://github.com/makeplane/plane-python-sdk/tree/main/examples).

## Contributing

See [CONTRIBUTING.md](https://github.com/makeplane/plane-python-sdk/blob/main/CONTRIBUTING.md) for local setup,
tests, and how to open a pull request.

## Support

- GitHub Issues: [github.com/makeplane/plane-python-sdk/issues](https://github.com/makeplane/plane-python-sdk/issues)
- Documentation: [developers.plane.so](https://developers.plane.so)
- Email: [support@plane.so](mailto:support@plane.so)

## License

MIT
