"""
Application-wide error handlers.
"""

from flask import render_template
from flask_wtf.csrf import CSRFError


def register_error_handlers(app):
    """Attach friendly error pages to the app."""

    @app.errorhandler(CSRFError)
    def handle_csrf_error(error):
        return (
            render_template(
                "errors/400.html",
                title="Bad Request",
                heading="Your session expired",
                message="Please go back, refresh the page and try again.",
            ),
            400,
        )

    @app.errorhandler(400)
    def handle_bad_request(error):
        return (
            render_template(
                "errors/400.html",
                title="Bad Request",
                heading="Bad request",
                message=getattr(
                    error, "description", "That request could not be handled."
                ),
            ),
            400,
        )

    @app.errorhandler(401)
    def handle_unauthorized(error):
        return (
            render_template(
                "errors/401.html",
                title="Unauthorized",
                heading="Please log in",
                message="You need an account to view this page.",
            ),
            401,
        )

    @app.errorhandler(403)
    def handle_forbidden(error):
        return (
            render_template(
                "errors/403.html",
                title="Forbidden",
                heading="You cannot do that",
                message="You do not have permission to access this page.",
            ),
            403,
        )

    @app.errorhandler(404)
    def handle_not_found(error):
        return (
            render_template(
                "errors/404.html",
                title="Page Not Found",
                heading="Page not found",
                message="The page you requested does not exist or has moved.",
            ),
            404,
        )

    @app.errorhandler(500)
    def handle_server_error(error):
        app.logger.exception("Unhandled server error")
        return (
            render_template(
                "errors/500.html",
                title="Server Error",
                heading="Something went wrong",
                message="An unexpected error occurred. Please try again in a moment.",
            ),
            500,
        )
