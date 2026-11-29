# Deployment Configuration

## Development environment

- Python 3.10 or newer
- Install the project dependencies in an isolated virtual environment.
- Keep credentials in local environment variables or a secret manager; never commit them.
- Run the unit tests before starting the application.

## Test environment

- Use a separate test account and isolated data store.
- Configure test-only credentials through the deployment platform's secret store.
- Run the automated tests and a smoke test against the test environment.
- Verify that logs contain no passwords, access tokens, or transcript secrets.

## Deployment prerequisites

- Approved release commit and a reviewed pull request.
- Supported Python runtime and installed dependencies.
- Environment variables and credentials provisioned outside source control.
- Health-check, logging, backup, and rollback procedures documented for the target platform.

## Deployment steps

1. Review and merge the release pull request.
2. Deploy the approved commit to the test environment.
3. Run automated tests and verify service health.
4. Obtain release approval before production deployment.
5. Deploy the same approved commit to production.
6. Monitor health checks and logs; roll back if acceptance criteria fail.

## Deployment status

Not deployed. This repository contains demonstration configuration only; no environment credentials or deployment target are configured.
