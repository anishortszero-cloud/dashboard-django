from django.urls import path
from .views import (
    BaseView, EventView, EventDetailView,
    CustomersView, AnalyticsView, ReviewsView, AppCalendarView,
    AppProfileView, PostDetailsView, EmailComposeView, EmailInboxView, EmailReadView, 
    EcomCheckoutView, EcomCustomersView, EcomProductsView, EcomProductDetailView, EcomProductGridView,  
    EcomProductListView,
    EcomProductOrderView,
    EcomInvoiceView,
    ChartistView, ChartJsView, ChartFlotView, ChartMorrisView, ChartPeityView, ChartSparklineView,
    WidgetView,
    UiAccordionView, AlertView, BadgeView, ButtonView, ButtonGroupView, CardView, CarouselView,
    DropdownView, ListGroupView, MediaObjectView, ModalView, GridView, PaginationView, PopoverView, ProgressbarView, TabView, TypographyView,
    UcLightgalleryView, UcNestableView, UcNouiSliderView, UcSweetAlertView, UcToastrView, UcSelect2View, MapJqvView,
    FormEditorSummernoteView, FormElementView, FormPickersView, FormValidationView, FormWizardView,
    TableBootstrapBasic, TableDatatableBasic,
    PageLockScreen, PageLogin, PageRegister, PageError400, PageError403, PageError404, PageError500, PageError503
)

urlpatterns = [
    path('', BaseView.as_view(), name='base'),
    path('event/', EventView.as_view(), name='event'),
    path('event-detail/', EventDetailView.as_view(), name='event_detail'),
    path('customers/', CustomersView.as_view(), name='customers'),
    path('analytics/', AnalyticsView.as_view(), name='analytics'),
    path('reviews/', ReviewsView.as_view(), name='reviews'),

    # Apps

    path('app-calendar/', AppCalendarView.as_view(), name='app_calendar'),
    path('app-profile/', AppProfileView.as_view(), name='app_profile'),
    path('post-details/', PostDetailsView.as_view(), name='post_details'),
    path('email-compose/', EmailComposeView.as_view(), name='email_compose'),
    path('email-inbox/', EmailInboxView.as_view(), name='email_inbox'),
    path('email-read/', EmailReadView.as_view(), name='email_read'),
    path('ecom-checkout/', EcomCheckoutView.as_view(), name='ecom_checkout'),
    path('ecom-customers/', EcomCustomersView.as_view(), name='ecom_customers'),
    path('ecom-products/', EcomProductsView.as_view(), name='ecom_products'),
    path('ecom-product-detail/', EcomProductDetailView.as_view(), name='ecom_product_detail'),
    path('ecom-product-grid/', EcomProductGridView.as_view(), name='ecom_product_grid'),
    path('ecom-product-list/', EcomProductListView.as_view(), name='ecom_product_list'),
    path('shop/ecom-product-order/', EcomProductOrderView.as_view(), name='ecom_product_order'),
    path('shop/ecom-invoice/', EcomInvoiceView.as_view(), name='ecom_invoice'),

    # charts

    path('chart-chartist/', ChartistView.as_view(), name='chart_chartist'),
    path('chart-chartjs/', ChartJsView.as_view(), name='chart_chartjs'),
    path('chart-flot/', ChartFlotView.as_view(), name='chart_flot'),
    path('chart-morris/', ChartMorrisView.as_view(), name='chart_morris'),
    path('chart-peity/', ChartPeityView.as_view(), name='chart_peity'),
    path('chart-sparkline/', ChartSparklineView.as_view(), name='chart_sparkline'),

    # widget

    path('widget-basic/', WidgetView.as_view(), name='widget_basic'),

    # bootstrap

    path('ui-accordion/', UiAccordionView.as_view(), name='ui_accordion'),
    path('ui-alert/', AlertView.as_view(), name='ui_alert'),
    path('ui-badge/', BadgeView.as_view(), name='ui_badge'),
    path('ui-button/', ButtonView.as_view(), name='ui_button'),
    path('ui-button-group/', ButtonGroupView.as_view(), name='ui_button_group'),
    path('ui-card/', CardView.as_view(), name='ui_card'),
    path('ui-carousel/', CarouselView.as_view(), name='ui_carousel'),
    path('ui-dropdown/', DropdownView.as_view(), name='ui_dropdown'),
    path('ui-list-group/', ListGroupView.as_view(), name='ui_list_group'),
    path('ui-media-object/', MediaObjectView.as_view(), name='ui_media_object'),
    path('ui-modal/', ModalView.as_view(), name='ui_modal'),
    path('ui-grid/', GridView.as_view(), name='ui_grid'),
    path('ui-pagination/', PaginationView.as_view(), name='ui_pagination'),
    path('ui-popover/', PopoverView.as_view(), name='ui_popover'),
    path('ui-progressbar/', ProgressbarView.as_view(), name='ui_progressbar'),
    path('ui-tab/', TabView.as_view(), name='ui_tab'),
    path('ui-typography/', TypographyView.as_view(), name='ui_typography'),

    # plugins

    path('uc-lightgallery/', UcLightgalleryView.as_view(), name='uc_lightgallery'),
    path('uc-nestable/', UcNestableView.as_view(), name='uc_nestable'),
    path('uc-noui-slider/', UcNouiSliderView.as_view(), name='uc_noui_slider'),
    path('uc-sweetalert/', UcSweetAlertView.as_view(), name='uc_sweetalert'),
    path('uc-toastr/', UcToastrView.as_view(), name='uc_toastr'),
    path('uc-select2/', UcSelect2View.as_view(), name='uc_select2'),
    path('map-jqv/', MapJqvView.as_view(), name='map_jqvmap'),

    # forms

    path('form-editor-summernote/', FormEditorSummernoteView.as_view(), name='form_editor_summernote'),
    path('form-element/', FormElementView.as_view(), name='form_element'),
    path('form-pickers/', FormPickersView.as_view(), name='form_pickers'),
    path('form-validation-jquery/', FormValidationView.as_view(), name='form_validation_jquery'),
    path('form-wizard/', FormWizardView.as_view(), name='form_wizard'),

    # table

    path('table-bootstrap-basic/', TableBootstrapBasic.as_view(), name='table_bootstrap_basic'),
    path('table-datatable-basic/', TableDatatableBasic.as_view(), name='table_datatable_basic'),

    #page

    path('page-lock-screen/', PageLockScreen.as_view(), name='page_lock_screen'),
    path('page-login/', PageLogin.as_view(), name='page_login'),
    path('page-register/', PageRegister.as_view(), name='page_register'),
    path('page-error-400/', PageError400.as_view(), name='page_error_400'),
    path('page-error-403/', PageError403.as_view(), name='page_error_403'),
    path('page-error-404/', PageError404.as_view(), name='page_error_404'),
    path('page-error-500/', PageError500.as_view(), name='page_error_500'),
    path('page-error-503/', PageError503.as_view(), name='page_error_503'),
]


