from django.views.generic import TemplateView
from django.shortcuts import render


class BaseView(TemplateView):
    template_name = 'base.html'

class EventView(TemplateView):
    template_name = 'pages/dashboard/event.html'

class EventDetailView(TemplateView):
    template_name = 'pages/dashboard/event-detail.html'



class CustomersView(TemplateView):
    template_name = 'pages/dashboard/customers.html'

class AnalyticsView(TemplateView):
    template_name = 'pages/dashboard/analytics.html'

class ReviewsView(TemplateView):
    template_name = 'pages/dashboard/reviews.html'
    
class AppCalendarView(TemplateView):
    template_name = 'pages/profile/app-calendar.html'

    def post(self, request, *args, **kwargs):
        return super().post(request, *args, **kwargs)

class AnalyticsView(TemplateView):
    template_name = 'pages/dashboard/analytics.html'

    def post(self, request, *args, **kwargs):
        return super().post(request, *args, **kwargs)

class ReviewsView(TemplateView):
    template_name = 'pages/dashboard/reviews.html'

    def post(self, request, *args, **kwargs):
        return super().post(request, *args, **kwargs)

class AppProfileView(TemplateView):
    template_name = 'pages/profile/app-profile.html'

class PostDetailsView(TemplateView):
    template_name = 'pages/profile/post-details.html'



class EmailComposeView(TemplateView):
    template_name = 'pages/profile/email/email-compose.html'

class EmailInboxView(TemplateView):
    template_name = 'pages/profile/email/email-inbox.html'

class EmailReadView(TemplateView):
    template_name = 'pages/profile/email/email-read.html'



class EcomCheckoutView(TemplateView):
    template_name = 'pages/profile/shop/ecom-checkout.html'

class EcomCustomersView(TemplateView):
    template_name = 'pages/profile/shop/ecom-customers.html'

class EcomProductsView(TemplateView):
    template_name = 'pages/profile/shop/ecom-products.html'

class EcomProductDetailView(TemplateView):
    template_name = 'pages/profile/shop/ecom-product-detail.html'

class EcomProductGridView(TemplateView):
    template_name = 'pages/profile/shop/ecom-product-grid.html'

class EcomProductOrderView(TemplateView):
    template_name = 'pages/profile/shop/ecom-product-order.html'

class EcomProductListView(TemplateView):
    template_name = 'pages/profile/shop/ecom-product-list.html'

class EcomInvoiceView(TemplateView):
    template_name = 'pages/profile/shop/ecom-invoice.html'



class ChartistView(TemplateView):
    template_name = 'pages/charts/chart-chartist.html'

class ChartJsView(TemplateView):
    template_name = 'pages/charts/chart-chartjs.html'

class ChartFlotView(TemplateView):  
    template_name = 'pages/charts/chart-flot.html'

class ChartMorrisView(TemplateView):
    template_name = 'pages/charts/chart-morris.html'

class ChartPeityView(TemplateView):
    template_name = 'pages/charts/chart-peity.html'

class ChartSparklineView(TemplateView):
    template_name = 'pages/charts/chart-sparkline.html'



class WidgetView(TemplateView):
    template_name = 'pages/widget/widget-basic.html' 



class UiAccordionView(TemplateView):
    template_name = "pages/bootstrap/ui-accordion.html"

class AlertView(TemplateView):
    template_name = "pages/bootstrap/ui-alert.html"

class BadgeView(TemplateView):
    template_name = "pages/bootstrap/ui-badge.html"

class ButtonView(TemplateView):
    template_name = "pages/bootstrap/ui-button.html"

class ButtonGroupView(TemplateView):
    template_name = "pages/bootstrap/ui-button-group.html"

class CardView(TemplateView):
    template_name = "pages/bootstrap/ui-card.html"

class CarouselView(TemplateView):
    template_name = "pages/bootstrap/ui-carousel.html"

class DropdownView(TemplateView):
    template_name = "pages/bootstrap/ui-dropdown.html"

class ListGroupView(TemplateView):
    template_name = "pages/bootstrap/ui-list-group.html"

class MediaObjectView(TemplateView):
    template_name = "pages/bootstrap/ui-media-object.html"

class ModalView(TemplateView):
    template_name = "pages/bootstrap/ui-modal.html"

class GridView(TemplateView):
    template_name = "pages/bootstrap/ui-grid.html"

class PaginationView(TemplateView):
    template_name = "pages/bootstrap/ui-pagination.html"

class PopoverView(TemplateView):
    template_name = "pages/bootstrap/ui-popover.html"

class ProgressbarView(TemplateView):
    template_name = "pages/bootstrap/ui-progressbar.html"

class TabView(TemplateView):
    template_name = "pages/bootstrap/ui-tab.html"

class TypographyView(TemplateView):
    template_name = "pages/bootstrap/ui-typography.html"



class UcLightgalleryView(TemplateView):
    template_name = "pages/plugins/uc-lightgallery.html"

class UcNestableView(TemplateView):
    template_name = "pages/plugins/uc-nestable.html"

class UcNouiSliderView(TemplateView):
    template_name = "pages/plugins/uc-noui-slider.html"

class UcSweetAlertView(TemplateView):
    template_name = "pages/plugins/uc-sweetalert.html"

class UcToastrView(TemplateView):
    template_name = "pages/plugins/uc-toastr.html"

class UcSelect2View(TemplateView):
    template_name = "pages/plugins/uc-select2.html"

class MapJqvView(TemplateView):
    template_name = "pages/plugins/map-jqvmap.html"



class FormEditorSummernoteView(TemplateView):
    template_name = "pages/forms/form-editor-summernote.html"

class FormElementView(TemplateView):
    template_name = "pages/forms/form-element.html"

class FormPickersView(TemplateView):
    template_name = "pages/forms/form-pickers.html"

class FormValidationView(TemplateView):
    template_name = "pages/forms/form-validation-jquery.html"

class FormWizardView(TemplateView):
    template_name = "pages/forms/form-wizard.html"


class TableBootstrapBasic(TemplateView):
    template_name = "pages/table/table-bootstrap-basic.html"

class TableDatatableBasic(TemplateView):
    template_name = "pages/table/table-datatable-basic.html"


class PageLockScreen(TemplateView):
    template_name = "pages/page/page-lock-screen.html"

class PageLogin(TemplateView):
    template_name = "pages/page/page-login.html"

class PageRegister(TemplateView):
    template_name = "pages/page/page-register.html"

class PageError400(TemplateView):
    template_name = "pages/page/page-error-400.html"

class PageError403(TemplateView):
    template_name = "pages/page/page-error-403.html"

class PageError404(TemplateView):
    template_name = "pages/page/page-error-404.html"

class PageError500(TemplateView):
    template_name = "pages/page/page-error-500.html"

class PageError503(TemplateView):
    template_name = "pages/page/page-error-503.html"








