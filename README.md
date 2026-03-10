### Frappe Ntfy

Simple, Private Push Notifications for Frappe & ERPNext

Frappe Ntfy extends the core Frappe Notification system to support ntfy.sh, an HTTP-based pub-sub notification service.

While Frappe comes with Email, Slack, and SMS channels out of the box, setting up real-time push notifications usually requires complex Firebase (FCM) configurations. Frappe Ntfy solves this by adding a dedicated "Ntfy" channel to the standard Notification DocType.

### Installation

You can install this app using the [bench](https://github.com/frappe/bench) CLI:

```bash
cd $PATH_TO_YOUR_BENCH
bench get-app $URL_OF_THIS_REPO --branch main
bench install-app frappe_ntfy
```

### Contributing

This app uses `pre-commit` for code formatting and linting. Please [install pre-commit](https://pre-commit.com/#installation) and enable it for this repository:

```bash
cd apps/frappe_ntfy
pre-commit install
```

Pre-commit is configured to use the following tools for checking and formatting your code:

- ruff
- eslint
- prettier
- pyupgrade

### License

mit
