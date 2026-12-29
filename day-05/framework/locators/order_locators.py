from typing import Final


class OrderLocators:
    form: Final = "#orderModal"
    total: Final = "#totalm"
    name_input: Final = "#name"
    country_input: Final = "#country"
    city_input: Final = "#city"
    card_input: Final = "#card"
    month_input: Final = "#month"
    year_input: Final = "#year"
    form_message: Final = "#orderModal #errors"
    submit_button: Final = "#orderModal .btn-primary"
    close_button: Final = "#orderModal .btn-secondary"
    confirmation: Final = ".sweet-alert"
    confirmation_title: Final = ".sweet-alert h2"
    confirmation_details: Final = ".sweet-alert p.lead"
    confirmation_ok_button: Final = ".sweet-alert button.confirm"
