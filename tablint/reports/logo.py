"""The Tablint mark, inlined so reports render without fetching a file."""

from markupsafe import Markup

LOGO_SVG = Markup(
    """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128" width="28" height="28" role="img" aria-label="Tablint logo">
  <path fill="currentColor" fill-rule="evenodd" d="M6 9H18V53H6ZM23 9H35V53H23ZM40 9H52V119H40ZM58 9H70V42L58 54ZM58 68L70 56V119H58ZM76 9H88V119H76ZM93 9H105V53H93ZM110 9H122V53H110Z"/>
</svg>"""
)
