"""
Custom wagtail_flexible_forms field blocks for the bakerydemo project.

This module demonstrates how to create custom StreamField form field blocks
with additional block-level settings (like CSS classes, placeholders, headings)
using Wagtail's StructBlock features.
"""

from django import forms
from wagtail.blocks import BooleanBlock, CharBlock, StructBlock, TextBlock
from wagtail_flexible_forms.blocks import CharFieldBlock, OptionalFormFieldBlock


class FieldSettingsBlock(StructBlock):
    """
    A reusable block for per-field settings that control presentation
    and behaviour of form fields in the front end.
    """

    css_class = CharBlock(
        required=False,
        help_text="Additional CSS classes for the field widget",
    )
    placeholder = CharBlock(
        required=False,
        help_text="Placeholder text shown inside the field",
    )
    heading = CharBlock(
        required=False,
        help_text="A heading to display before this field in the form",
    )

    class Meta:
        icon = "cog"
        label = "Field settings"
        collapsed = True


class BakeryCharFieldBlock(OptionalFormFieldBlock):
    """
    A custom CharFieldBlock that adds a ``settings`` child block.

    The nested ``FieldSettingsBlock`` lets editors configure:
    - ``css_class``   → added to the rendered ``<input>`` element
    - ``placeholder`` → ``placeholder`` attribute on the ``<input>``
    - ``heading``     → a short heading rendered above the field

    This demonstrates how Wagtail StreamField block meta-options
    (``collapsed``) and nested StructBlocks can be used to build
    powerful, configurable form field types.
    """

    default_value = CharBlock(required=False, label="Default value")

    settings = FieldSettingsBlock(collapsed=True)

    class Meta:
        label = "Styled text field"
        icon = "pilcrow"

    def get_widget(self, struct_value):
        """
        Build a TextInput widget whose ``attrs`` are driven by the
        block-level ``settings`` values.
        """
        widget_attrs = {}
        settings = struct_value.get("settings", {})

        if settings.get("placeholder"):
            widget_attrs["placeholder"] = settings["placeholder"]
        if settings.get("css_class"):
            widget_attrs["class"] = settings["css_class"]

        return forms.TextInput(attrs=widget_attrs)

    def get_field_kwargs(self, struct_value):
        """
        Pass any extra kwargs to the Django form field based on settings.
        """
        kwargs = super().get_field_kwargs(struct_value)
        # If you wanted to hide the label when a heading is used,
        # you could do something like:
        # settings = struct_value.get("settings", {})
        # if settings.get("heading"):
        #     kwargs["label"] = ""
        return kwargs
