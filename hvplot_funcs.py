"""مولّد تلقائياً — مكتبة hvplot لـ APL.

رسم بياني سريع للبيانات.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hvplot، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HVPLOT_FUNCS = {
    "اتش_في_بلوت_باكيند_ترانسفورمس_UNSET": "hvplot.backend_transforms.UNSET",
    "اتش_في_بلوت_بانداس_باتش": "hvplot.pandas.patch",
    "اتش_في_بلوت_بلوتينج_بلوت": "hvplot.plotting.plot",
    "اتش_في_بلوت_بلوتينج_بوكسبلوت_سيريس": "hvplot.plotting.boxplot_series",
    "اتش_في_بلوت_بلوتينج_بوكسبلوت_فرام": "hvplot.plotting.boxplot_frame",
    "اتش_في_بلوت_بلوتينج_بوكسبلوت_فرام_جراوبي": "hvplot.plotting.boxplot_frame_groupby",
    "اتش_في_بلوت_بلوتينج_كور_هف_بلوت": "hvplot.plotting.core.hvPlot",
    "اتش_في_بلوت_بلوتينج_كور_هف_بلوت_أساس": "hvplot.plotting.core.hvPlotBase",
    "اتش_في_بلوت_بلوتينج_كور_هف_بلوت_أساس_يكسبلورير": "hvplot.plotting.core.hvPlotBase.explorer",
    "اتش_في_بلوت_بلوتينج_كور_هف_بلوت_تابولار": "hvplot.plotting.core.hvPlotTabular",
    "اتش_في_بلوت_بلوتينج_كور_هف_بلوت_تابولار_اري": "hvplot.plotting.core.hvPlotTabular.area",
    "اتش_في_بلوت_بلوتينج_كور_هف_بلوت_تابولار_باثس": "hvplot.plotting.core.hvPlotTabular.paths",
    "اتش_في_بلوت_بلوتينج_كور_هف_بلوت_تابولار_بار": "hvplot.plotting.core.hvPlotTabular.bar",
    "اتش_في_بلوت_بلوتينج_كور_هف_بلوت_تابولار_باره": "hvplot.plotting.core.hvPlotTabular.barh",
    "اتش_في_بلوت_بلوتينج_كور_هف_بلوت_تابولار_بوكس": "hvplot.plotting.core.hvPlotTabular.box",
    "اتش_في_بلوت_بلوتينج_كور_هف_بلوت_تابولار_بولارس": "hvplot.plotting.core.hvPlotTabularPolars",
    "اتش_في_بلوت_بلوتينج_كور_هف_بلوت_تابولار_بوليجونس": "hvplot.plotting.core.hvPlotTabular.polygons",
    "اتش_في_بلوت_بلوتينج_كور_هف_بلوت_تابولار_بوينتس": "hvplot.plotting.core.hvPlotTabular.points",
    "اتش_في_بلوت_بلوتينج_كور_هف_بلوت_تابولار_بيفاريات": "hvplot.plotting.core.hvPlotTabular.bivariate",
    "اتش_في_بلوت_بلوتينج_كور_هف_بلوت_تابولار_تابل": "hvplot.plotting.core.hvPlotTabular.table",
    "اتش_في_بلوت_بلوتينج_كور_هف_بلوت_تابولار_داتاسيت": "hvplot.plotting.core.hvPlotTabular.dataset",
    "اتش_في_بلوت_بلوتينج_كور_هف_بلوت_تابولار_دوك_DB": "hvplot.plotting.core.hvPlotTabularDuckDB",
    "اتش_في_بلوت_بلوتينج_كور_هف_بلوت_تابولار_دينسيتي": "hvplot.plotting.core.hvPlotTabular.density",
    "اتش_في_بلوت_بلوتينج_كور_هف_بلوت_تابولار_ستيب": "hvplot.plotting.core.hvPlotTabular.step",
    "اتش_في_بلوت_بلوتينج_كور_هف_بلوت_تابولار_سطر": "hvplot.plotting.core.hvPlotTabular.line",
    "اتش_في_بلوت_بلوتينج_كور_هف_بلوت_تابولار_سكاتير": "hvplot.plotting.core.hvPlotTabular.scatter",
    "اتش_في_بلوت_بلوتينج_كور_هف_بلوت_تابولار_فيكتورفيلد": "hvplot.plotting.core.hvPlotTabular.vectorfield",
    "اتش_في_بلوت_بلوتينج_كور_هف_بلوت_تابولار_فيولين": "hvplot.plotting.core.hvPlotTabular.violin",
    "اتش_في_بلوت_بلوتينج_كور_هف_بلوت_تابولار_كد": "hvplot.plotting.core.hvPlotTabular.kde",
    "اتش_في_بلوت_بلوتينج_كور_هف_بلوت_تابولار_لابيلس": "hvplot.plotting.core.hvPlotTabular.labels",
    "اتش_في_بلوت_بلوتينج_كور_هف_بلوت_تابولار_هيتماب": "hvplot.plotting.core.hvPlotTabular.heatmap",
    "اتش_في_بلوت_بلوتينج_كور_هف_بلوت_تابولار_هيست": "hvplot.plotting.core.hvPlotTabular.hist",
    "اتش_في_بلوت_بلوتينج_كور_هف_بلوت_تابولار_هيكسبين": "hvplot.plotting.core.hvPlotTabular.hexbin",
    "اتش_في_بلوت_بلوتينج_كور_هف_بلوت_تابولار_وهلك": "hvplot.plotting.core.hvPlotTabular.ohlc",
    "اتش_في_بلوت_بلوتينج_كور_هف_بلوت_تابولار_يروربارس": "hvplot.plotting.core.hvPlotTabular.errorbars",
    "اتش_في_بلوت_بلوتينج_كور_هف_بلوت_رجب": "hvplot.plotting.core.hvPlot.rgb",
    "اتش_في_بلوت_بلوتينج_كور_هف_بلوت_كسوجريد": "hvplot.plotting.core.hvPlotXugrid",
    "اتش_في_بلوت_بلوتينج_كور_هف_بلوت_كسوجريد_تريميش": "hvplot.plotting.core.hvPlotXugrid.trimesh",
    "اتش_في_بلوت_بلوتينج_كور_هف_بلوت_كوادميش": "hvplot.plotting.core.hvPlot.quadmesh",
    "اتش_في_بلوت_بلوتينج_كور_هف_بلوت_كونتاور": "hvplot.plotting.core.hvPlot.contour",
    "اتش_في_بلوت_بلوتينج_كور_هف_بلوت_كونتاورف": "hvplot.plotting.core.hvPlot.contourf",
    "اتش_في_بلوت_بلوتينج_كور_هف_بلوت_يماج": "hvplot.plotting.core.hvPlot.image",
    "اتش_في_بلوت_بلوتينج_هيست_سيريس": "hvplot.plotting.hist_series",
    "اتش_في_بلوت_بلوتينج_هيست_فرام": "hvplot.plotting.hist_frame",
    "اتش_في_بلوت_بوست_باتش": "hvplot.post_patch",
    "اتش_في_بلوت_بولارس_باتش": "hvplot.polars.patch",
    "اتش_في_بلوت_بيند": "hvplot.bind",
    "اتش_في_بلوت_داسك_باتش": "hvplot.dask.patch",
    "اتش_في_بلوت_داسك_داسك_ينتيراكتيف": "hvplot.dask.DaskInteractive",
    "اتش_في_بلوت_داسك_داسك_ينتيراكتيف_ابليس": "hvplot.dask.DaskInteractive.applies",
    "اتش_في_بلوت_داسك_داسك_ينتيراكتيف_كومبوت": "hvplot.dask.DaskInteractive.compute",
    "اتش_في_بلوت_دوكدب_باتش": "hvplot.duckdb.patch",
    "اتش_في_بلوت_كساري_X_اري_ينتيراكتيف": "hvplot.xarray.XArrayInteractive",
    "اتش_في_بلوت_كساري_X_اري_ينتيراكتيف_ابليس": "hvplot.xarray.XArrayInteractive.applies",
    "اتش_في_بلوت_كساري_X_اري_ينتيراكتيف_سيل": "hvplot.xarray.XArrayInteractive.sel",
    "اتش_في_بلوت_كساري_X_اري_ينتيراكتيف_يسيل": "hvplot.xarray.XArrayInteractive.isel",
    "اتش_في_بلوت_كساري_باتش": "hvplot.xarray.patch",
    "اتش_في_بلوت_كونفيرتير_ستريمينج_كالابل": "hvplot.converter.StreamingCallable",
    "اتش_في_بلوت_كونفيرتير_ستريمينج_كالابل_إيقاف": "hvplot.converter.StreamingCallable.stop",
    "اتش_في_بلوت_كونفيرتير_ستريمينج_كالابل_بدء": "hvplot.converter.StreamingCallable.start",
    "اتش_في_بلوت_كونفيرتير_ستريمينج_كالابل_كلون": "hvplot.converter.StreamingCallable.clone",
    "اتش_في_بلوت_كونفيرتير_هولو_عروض_كونفيرتير": "hvplot.converter.HoloViewsConverter",
    "اتش_في_بلوت_كونفيرتير_هولو_عروض_كونفيرتير_اري": "hvplot.converter.HoloViewsConverter.area",
    "اتش_في_بلوت_كونفيرتير_هولو_عروض_كونفيرتير_باثس": "hvplot.converter.HoloViewsConverter.paths",
    "اتش_في_بلوت_كونفيرتير_هولو_عروض_كونفيرتير_بار": "hvplot.converter.HoloViewsConverter.bar",
    "اتش_في_بلوت_كونفيرتير_هولو_عروض_كونفيرتير_باره": "hvplot.converter.HoloViewsConverter.barh",
    "اتش_في_بلوت_كونفيرتير_هولو_عروض_كونفيرتير_بوكس": "hvplot.converter.HoloViewsConverter.box",
    "اتش_في_بلوت_كونفيرتير_هولو_عروض_كونفيرتير_بوليجونس": "hvplot.converter.HoloViewsConverter.polygons",
    "اتش_في_بلوت_كونفيرتير_هولو_عروض_كونفيرتير_بوينتس": "hvplot.converter.HoloViewsConverter.points",
    "اتش_في_بلوت_كونفيرتير_هولو_عروض_كونفيرتير_بيفاريات": "hvplot.converter.HoloViewsConverter.bivariate",
    "اتش_في_بلوت_كونفيرتير_هولو_عروض_كونفيرتير_تابل": "hvplot.converter.HoloViewsConverter.table",
    "اتش_في_بلوت_كونفيرتير_هولو_عروض_كونفيرتير_تريميش": "hvplot.converter.HoloViewsConverter.trimesh",
    "اتش_في_بلوت_كونفيرتير_هولو_عروض_كونفيرتير_تشارت": "hvplot.converter.HoloViewsConverter.chart",
    "اتش_في_بلوت_كونفيرتير_هولو_عروض_كونفيرتير_داتاسيت": "hvplot.converter.HoloViewsConverter.dataset",
    "اتش_في_بلوت_كونفيرتير_هولو_عروض_كونفيرتير_دينسيتي": "hvplot.converter.HoloViewsConverter.density",
    "اتش_في_بلوت_كونفيرتير_هولو_عروض_كونفيرتير_رجب": "hvplot.converter.HoloViewsConverter.rgb",
    "اتش_في_بلوت_كونفيرتير_هولو_عروض_كونفيرتير_ستيب": "hvplot.converter.HoloViewsConverter.step",
    "اتش_في_بلوت_كونفيرتير_هولو_عروض_كونفيرتير_سطر": "hvplot.converter.HoloViewsConverter.line",
    "اتش_في_بلوت_كونفيرتير_هولو_عروض_كونفيرتير_سكاتير": "hvplot.converter.HoloViewsConverter.scatter",
    "اتش_في_بلوت_كونفيرتير_هولو_عروض_كونفيرتير_سينجل_تشارت": "hvplot.converter.HoloViewsConverter.single_chart",
    "اتش_في_بلوت_كونفيرتير_هولو_عروض_كونفيرتير_فيكتورفيلد": "hvplot.converter.HoloViewsConverter.vectorfield",
    "اتش_في_بلوت_كونفيرتير_هولو_عروض_كونفيرتير_فيولين": "hvplot.converter.HoloViewsConverter.violin",
    "اتش_في_بلوت_كونفيرتير_هولو_عروض_كونفيرتير_كد": "hvplot.converter.HoloViewsConverter.kde",
    "اتش_في_بلوت_كونفيرتير_هولو_عروض_كونفيرتير_كوادميش": "hvplot.converter.HoloViewsConverter.quadmesh",
    "اتش_في_بلوت_كونفيرتير_هولو_عروض_كونفيرتير_كونتاور": "hvplot.converter.HoloViewsConverter.contour",
    "اتش_في_بلوت_كونفيرتير_هولو_عروض_كونفيرتير_كونتاورف": "hvplot.converter.HoloViewsConverter.contourf",
    "اتش_في_بلوت_كونفيرتير_هولو_عروض_كونفيرتير_لابيلس": "hvplot.converter.HoloViewsConverter.labels",
    "اتش_في_بلوت_كونفيرتير_هولو_عروض_كونفيرتير_هيتماب": "hvplot.converter.HoloViewsConverter.heatmap",
    "اتش_في_بلوت_كونفيرتير_هولو_عروض_كونفيرتير_هيست": "hvplot.converter.HoloViewsConverter.hist",
    "اتش_في_بلوت_كونفيرتير_هولو_عروض_كونفيرتير_هيكسبين": "hvplot.converter.HoloViewsConverter.hexbin",
    "اتش_في_بلوت_كونفيرتير_هولو_عروض_كونفيرتير_وهلك": "hvplot.converter.HoloViewsConverter.ohlc",
    "اتش_في_بلوت_كونفيرتير_هولو_عروض_كونفيرتير_يروربارس": "hvplot.converter.HoloViewsConverter.errorbars",
    "اتش_في_بلوت_كونفيرتير_هولو_عروض_كونفيرتير_يماج": "hvplot.converter.HoloViewsConverter.image",
    "اتش_في_بلوت_نيتوركس_دراو": "hvplot.networkx.draw",
    "اتش_في_بلوت_نيتوركس_دراو_بلانار": "hvplot.networkx.draw_planar",
    "اتش_في_بلوت_نيتوركس_دراو_سبرينج": "hvplot.networkx.draw_spring",
    "اتش_في_بلوت_نيتوركس_دراو_سبيكترال": "hvplot.networkx.draw_spectral",
    "اتش_في_بلوت_نيتوركس_دراو_سيركولار": "hvplot.networkx.draw_circular",
    "اتش_في_بلوت_نيتوركس_دراو_شيل": "hvplot.networkx.draw_shell",
    "اتش_في_بلوت_نيتوركس_دراو_عشوائي": "hvplot.networkx.draw_random",
    "اتش_في_بلوت_نيتوركس_دراو_كامادا_كاوي": "hvplot.networkx.draw_kamada_kawai",
    "اتش_في_بلوت_نيتوركس_دراو_نيتوركس": "hvplot.networkx.draw_networkx",
    "اتش_في_بلوت_نيتوركس_دراو_نيتوركس_لابيلس": "hvplot.networkx.draw_networkx_labels",
    "اتش_في_بلوت_نيتوركس_دراو_نيتوركس_نوديس": "hvplot.networkx.draw_networkx_nodes",
    "اتش_في_بلوت_نيتوركس_دراو_نيتوركس_يدجيس": "hvplot.networkx.draw_networkx_edges",
    "اتش_في_بلوت_وتيل_بروج_إلى_كارتوبي": "hvplot.util.proj_to_cartopy",
    "اتش_في_بلوت_وتيل_بروج_هل_لاتلونج": "hvplot.util.proj_is_latlong",
    "اتش_في_بلوت_وتيل_بروسيس_ديريفيد_تاريخ_ووقت_بانداس": "hvplot.util.process_derived_datetime_pandas",
    "اتش_في_بلوت_وتيل_بروسيس_ديريفيد_تاريخ_ووقت_كساري": "hvplot.util.process_derived_datetime_xarray",
    "اتش_في_بلوت_وتيل_بروسيس_ديناميك_ارجس": "hvplot.util.process_dynamic_args",
    "اتش_في_بلوت_وتيل_بروسيس_كرس": "hvplot.util.process_crs",
    "اتش_في_بلوت_وتيل_بروسيس_كساري": "hvplot.util.process_xarray",
    "اتش_في_بلوت_وتيل_بروسيس_ينتاك": "hvplot.util.process_intake",
    "اتش_في_بلوت_وتيل_تشيك_كرس": "hvplot.util.check_crs",
    "اتش_في_بلوت_وتيل_تشيك_ليبراري": "hvplot.util.check_library",
    "اتش_في_بلوت_وتيل_جلب_يبي": "hvplot.util.get_ipy",
    "اتش_في_بلوت_وتيل_ريديم": "hvplot.util.redim_",
    "اتش_في_بلوت_وتيل_ريلابيل": "hvplot.util.relabel",
    "اتش_في_بلوت_وتيل_ريلابيل_ريديم": "hvplot.util.relabel_redim",
    "اتش_في_بلوت_وتيل_سوبورت_فهرس": "hvplot.util.support_index",
    "اتش_في_بلوت_وتيل_صفّي_وبتس": "hvplot.util.filter_opts",
    "اتش_في_بلوت_وتيل_هل_بولارس": "hvplot.util.is_polars",
    "اتش_في_بلوت_وتيل_هل_تابولار": "hvplot.util.is_tabular",
    "اتش_في_بلوت_وتيل_هل_جيوداتافرام": "hvplot.util.is_geodataframe",
    "اتش_في_بلوت_وتيل_هل_داسك": "hvplot.util.is_dask",
    "اتش_في_بلوت_وتيل_هل_دوكدب": "hvplot.util.is_duckdb",
    "اتش_في_بلوت_وتيل_هل_ستريمز": "hvplot.util.is_streamz",
    "اتش_في_بلوت_وتيل_هل_سيريس": "hvplot.util.is_series",
    "اتش_في_بلوت_وتيل_هل_قائمة_ليك": "hvplot.util.is_list_like",
    "اتش_في_بلوت_وتيل_هل_كساري": "hvplot.util.is_xarray",
    "اتش_في_بلوت_وتيل_هل_كساري_داتاري": "hvplot.util.is_xarray_dataarray",
    "اتش_في_بلوت_وتيل_هل_كسوجريد": "hvplot.util.is_xugrid",
    "اتش_في_بلوت_وتيل_هل_كسول_بيانات": "hvplot.util.is_lazy_data",
    "اتش_في_بلوت_وتيل_هل_كودف": "hvplot.util.is_cudf",
    "اتش_في_بلوت_وتيل_هل_مبل_كماب": "hvplot.util.is_mpl_cmap",
    "اتش_في_بلوت_وتيل_هل_يبيس": "hvplot.util.is_ibis",
    "اتش_في_بلوت_وتيل_هل_ينتاك": "hvplot.util.is_intake",
    "اتش_في_بلوت_وتيل_ويث_هف_يكستينسيون": "hvplot.util.with_hv_extension",
    "اتش_في_بلوت_وتيل_يمبورت_جيوفيوس": "hvplot.util.import_geoviews",
    "اتش_في_بلوت_وتيل_يمبورت_داتاشادير": "hvplot.util.import_datashader",
    "اتش_في_بلوت_وتيل_ينستانتيات_كرس_نص": "hvplot.util.instantiate_crs_str",
    "اتش_في_بلوت_وتيليتيس_ساف": "hvplot.utilities.save",
    "اتش_في_بلوت_وتيليتيس_شو": "hvplot.utilities.show",
    "اتش_في_بلوت_وتيليتيس_هفبلوت_يكستينسيون": "hvplot.utilities.hvplot_extension",
    "اتش_في_بلوت_وتيليتيس_هيلب": "hvplot.utilities.help",
    "اتش_في_بلوت_وي_ادفانسيد": "hvplot.ui.Advanced",
    "اتش_في_بلوت_وي_اكسيس": "hvplot.ui.Axes",
    "اتش_في_بلوت_وي_جيوجرافيك": "hvplot.ui.Geographic",
    "اتش_في_بلوت_وي_ستاتوس_بار": "hvplot.ui.StatusBar",
    "اتش_في_بلوت_وي_ستيل": "hvplot.ui.Style",
    "اتش_في_بلوت_وي_كولورمابينج": "hvplot.ui.Colormapping",
    "اتش_في_بلوت_وي_كونترولس": "hvplot.ui.Controls",
    "اتش_في_بلوت_وي_لابيلس": "hvplot.ui.Labels",
    "اتش_في_بلوت_وي_هف_بلوت_يكسبلورير": "hvplot.ui.hvPlotExplorer",
    "اتش_في_بلوت_وي_هف_بلوت_يكسبلورير_بلوت_كود": "hvplot.ui.hvPlotExplorer.plot_code",
    "اتش_في_بلوت_وي_هف_بلوت_يكسبلورير_ساف": "hvplot.ui.hvPlotExplorer.save",
    "اتش_في_بلوت_وي_هف_بلوت_يكسبلورير_سيتينجس": "hvplot.ui.hvPlotExplorer.settings",
    "اتش_في_بلوت_وي_هف_بلوت_يكسبلورير_فروم_بيانات": "hvplot.ui.hvPlotExplorer.from_data",
    "اتش_في_بلوت_وي_هف_بلوت_يكسبلورير_هفبلوت": "hvplot.ui.hvPlotExplorer.hvplot",
    "اتش_في_بلوت_وي_هف_بيانات_فرام_يكسبلورير": "hvplot.ui.hvDataFrameExplorer",
    "اتش_في_بلوت_وي_هف_بيانات_فرام_يكسبلورير_كسليم": "hvplot.ui.hvDataFrameExplorer.xlim",
    "اتش_في_بلوت_وي_هف_بيانات_فرام_يكسبلورير_يليم": "hvplot.ui.hvDataFrameExplorer.ylim",
    "اتش_في_بلوت_وي_هف_جريد_يكسبلورير": "hvplot.ui.hvGridExplorer",
    "اتش_في_بلوت_وي_هف_جريد_يكسبلورير_كسليم": "hvplot.ui.hvGridExplorer.xlim",
    "اتش_في_بلوت_وي_هف_جريد_يكسبلورير_يليم": "hvplot.ui.hvGridExplorer.ylim",
    "اتش_في_بلوت_وي_هف_جيوم_يكسبلورير": "hvplot.ui.hvGeomExplorer",
    "اتش_في_بلوت_وي_هف_جيوم_يكسبلورير_كسليم": "hvplot.ui.hvGeomExplorer.xlim",
    "اتش_في_بلوت_وي_هف_جيوم_يكسبلورير_يليم": "hvplot.ui.hvGeomExplorer.ylim",
    "اتش_في_بلوت_وي_وبيراتيونس": "hvplot.ui.Operations",
    "اتش_في_بلوت_وي_يكسبلورير": "hvplot.ui.explorer",
    "اتش_في_بلوت_ينتيراكتيف_ينتيراكتيف": "hvplot.interactive.Interactive",
    "اتش_في_بلوت_ينتيراكتيف_ينتيراكتيف_ابليس": "hvplot.interactive.Interactive.applies",
    "اتش_في_بلوت_ينتيراكتيف_ينتيراكتيف_اوتبوت": "hvplot.interactive.Interactive.output",
    "اتش_في_بلوت_ينتيراكتيف_ينتيراكتيف_بانيل": "hvplot.interactive.Interactive.panel",
    "اتش_في_بلوت_ينتيراكتيف_ينتيراكتيف_دماب": "hvplot.interactive.Interactive.dmap",
    "اتش_في_بلوت_ينتيراكتيف_ينتيراكتيف_لياوت": "hvplot.interactive.Interactive.layout",
    "اتش_في_بلوت_ينتيراكتيف_ينتيراكتيف_هولوفيوس": "hvplot.interactive.Interactive.holoviews",
    "اتش_في_بلوت_ينتيراكتيف_ينتيراكتيف_ويدجيتس": "hvplot.interactive.Interactive.widgets",
    "اتش_في_بلوت_ينتيراكتيف_ينتيراكتيف_يفال": "hvplot.interactive.Interactive.eval",
}

HVPLOT_CONSTS = {
    "اتش_في_بلوت_وي_MAX_ROWS": "hvplot.ui.MAX_ROWS",
    "اتش_في_بلوت_وي_كونترولس_WIDTH": "hvplot.ui.CONTROLS_WIDTH",
}

IMPORT_MODULES = ['hvplot', 'hvplot.backend_transforms', 'hvplot.converter', 'hvplot.dask', 'hvplot.duckdb', 'hvplot.interactive', 'hvplot.networkx', 'hvplot.pandas', 'hvplot.plotting', 'hvplot.plotting.andrews_curves', 'hvplot.plotting.core', 'hvplot.plotting.lag_plot', 'hvplot.plotting.parallel_coordinates', 'hvplot.plotting.scatter_matrix', 'hvplot.polars', 'hvplot.ui', 'hvplot.util', 'hvplot.utilities', 'hvplot.xarray']
IMPORT_CHECK = r"(?<![\w.])(?:hvplot)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HVPLOT_HELP = [
    "# hvplot - رسم بياني سريع للبيانات",
]

_HVPLOT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hvplot_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HVPLOT_CONSTS:
        return HVPLOT_CONSTS[word]
    if word in HVPLOT_FUNCS:
        return HVPLOT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HVPLOT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HVPLOT_TOKEN.sub(_hvplot_replace, text)
