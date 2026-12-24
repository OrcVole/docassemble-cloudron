[0.1.3]
* Upstream docassemble 1.10.20 to 1.10.24.
* Security fix from upstream (1.10.24): sign-in with Auth0 or Azure now requires a verified email address. The package sets up neither.
* Changed upstream (1.10.21, refined in 1.10.23): text typed by users is now filtered to remove Markdown as well as HTML, and `verbatim()` behaves differently when exporting to XLSX.
* Changed upstream (1.10.22): live help uses websocket connections only, without the polling fallback. Gotenberg, if you configured it, is assumed to be version 9 (1.10.24).
* Fixed upstream (1.10.24): the live help chat between a user and a monitor connects; in 0.1.2 it failed.
* Database changes on the first start: a column recording the git commit of installed packages, and an index on stored sessions.
* Two package patches are gone because upstream 1.10.22 carries the same fixes: the Redis password for live help, and the two background OCR bugs.
* Package patch: API key permissions are still read consistently (upstream unchanged).
* Base image cloudron/base 6.0.3.

[0.1.2]
* Upstream docassemble 1.10.16 to 1.10.20.
* Security fix from upstream (1.10.19): a `next` address containing a backslash could get past the check that blocks links to other sites after sign-in.
* Security hardening from upstream (1.10.18): several holes found by an AI code review were closed. Also in 1.10.18: the text-to-speech service may be left unconfigured, empty PDF annotations are handled, and the log rotation restarts the server less often.
* Fixed in upstream 1.10.20: two-factor sign-in with an authenticator app.
* Package patch: API key permissions are still read consistently (upstream unchanged).

[0.1.1]
* Upstream docassemble 1.10.15 to 1.10.16: upgraded Python dependencies (all but nltk), CodeMirror and jQuery.
* If you installed third-party Python packages, upstream warns that you may meet dependency conflicts and that interviews may need updating.
* Base image cloudron/base 6.0.2.
* Package patch: API key permissions are now read consistently.

[0.1.0]
* New package for docassemble 1.10.15, built from cloudron/base 6.0.1 with Python 3.15. It replaces the earlier v0.1 package and is a fresh install, not an update to it.
* Services come from Cloudron addons: PostgreSQL, Redis (also the background-task broker), LDAP sign-in, outgoing mail and scheduled jobs.
* config.yml is written once and kept; settings changed in docassemble's editor survive restarts.
* Live help: the websocket server now sends the Redis password.
* Sign-in with Cloudron accounts through LDAP (docassemble's WhoAmI check replaced; anonymous binds refused).
* PDFs use Tinos, metric-compatible with Times New Roman; STIX Two Text and Source Serif 4 included. Your own fonts go in /app/data/fonts.
* Background OCR returns text again (two upstream bugs fixed); background tasks no longer share database connections under load.
* Memory limit 4.5 GiB, measured.
* Thanks to timconsidine, whose community package first ran docassemble on Cloudron addons with Redis as the task broker.
