"""مولّد تلقائياً — مكتبة vonage_video لـ APL.

مكتبة vonage_video للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية vonage_video، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VONAGE_VIDEO_FUNCS = {
    "فوناج_فيديو_فيديو_فيديو": "vonage_video.video.Video",
    "فوناج_فيديو_فيديو_فيديو_أضف_تدفق_إلى_ارتشيف": "vonage_video.video.Video.add_stream_to_archive",
    "فوناج_فيديو_فيديو_فيديو_أضف_تدفق_إلى_برودكاست": "vonage_video.video.Video.add_stream_to_broadcast",
    "فوناج_فيديو_فيديو_فيديو_إنشاء_سيسيون": "vonage_video.video.Video.create_session",
    "فوناج_فيديو_فيديو_فيديو_إيقاف_ارتشيف": "vonage_video.video.Video.stop_archive",
    "فوناج_فيديو_فيديو_فيديو_إيقاف_برودكاست": "vonage_video.video.Video.stop_broadcast",
    "فوناج_فيديو_فيديو_فيديو_إيقاف_كابتيونس": "vonage_video.video.Video.stop_captions",
    "فوناج_فيديو_فيديو_فيديو_إيقاف_يكسبيرينك_كومبوسير": "vonage_video.video.Video.stop_experience_composer",
    "فوناج_فيديو_فيديو_فيديو_احذف_ارتشيف": "vonage_video.video.Video.delete_archive",
    "فوناج_فيديو_فيديو_فيديو_احذف_تدفق_فروم_ارتشيف": "vonage_video.video.Video.remove_stream_from_archive",
    "فوناج_فيديو_فيديو_فيديو_احذف_تدفق_فروم_برودكاست": "vonage_video.video.Video.remove_stream_from_broadcast",
    "فوناج_فيديو_فيديو_فيديو_بدء_ارتشيف": "vonage_video.video.Video.start_archive",
    "فوناج_فيديو_فيديو_فيديو_بدء_اوديو_كونيكتور": "vonage_video.video.Video.start_audio_connector",
    "فوناج_فيديو_فيديو_فيديو_بدء_برودكاست": "vonage_video.video.Video.start_broadcast",
    "فوناج_فيديو_فيديو_فيديو_بدء_كابتيونس": "vonage_video.video.Video.start_captions",
    "فوناج_فيديو_فيديو_فيديو_بدء_يكسبيرينك_كومبوسير": "vonage_video.video.Video.start_experience_composer",
    "فوناج_فيديو_فيديو_فيديو_بلي_دتمف": "vonage_video.video.Video.play_dtmf",
    "فوناج_فيديو_فيديو_فيديو_تشانج_ارتشيف_لياوت": "vonage_video.video.Video.change_archive_layout",
    "فوناج_فيديو_فيديو_فيديو_تشانج_برودكاست_لياوت": "vonage_video.video.Video.change_broadcast_layout",
    "فوناج_فيديو_فيديو_فيديو_تشانج_تدفق_لياوت": "vonage_video.video.Video.change_stream_layout",
    "فوناج_فيديو_فيديو_فيديو_جلب_ارتشيف": "vonage_video.video.Video.get_archive",
    "فوناج_فيديو_فيديو_فيديو_جلب_برودكاست": "vonage_video.video.Video.get_broadcast",
    "فوناج_فيديو_فيديو_فيديو_جلب_تدفق": "vonage_video.video.Video.get_stream",
    "فوناج_فيديو_فيديو_فيديو_جلب_يكسبيرينك_كومبوسير": "vonage_video.video.Video.get_experience_composer",
    "فوناج_فيديو_فيديو_فيديو_جينيرات_كلينت_توكين": "vonage_video.video.Video.generate_client_token",
    "فوناج_فيديو_فيديو_فيديو_ديسابل_موت_كل_ستريمس": "vonage_video.video.Video.disable_mute_all_streams",
    "فوناج_فيديو_فيديو_فيديو_ديسكونيكت_كلينت": "vonage_video.video.Video.disconnect_client",
    "فوناج_فيديو_فيديو_فيديو_سيند_سيجنال": "vonage_video.video.Video.send_signal",
    "فوناج_فيديو_فيديو_فيديو_قائمة_ارتشيفيس": "vonage_video.video.Video.list_archives",
    "فوناج_فيديو_فيديو_فيديو_قائمة_برودكاستس": "vonage_video.video.Video.list_broadcasts",
    "فوناج_فيديو_فيديو_فيديو_قائمة_ستريمس": "vonage_video.video.Video.list_streams",
    "فوناج_فيديو_فيديو_فيديو_قائمة_يكسبيرينك_كومبوسيرس": "vonage_video.video.Video.list_experience_composers",
    "فوناج_فيديو_فيديو_فيديو_موت_تدفق": "vonage_video.video.Video.mute_stream",
    "فوناج_فيديو_فيديو_فيديو_موت_كل_ستريمس": "vonage_video.video.Video.mute_all_streams",
    "فوناج_فيديو_فيديو_فيديو_ينيتيات_سيب_استدعاء": "vonage_video.video.Video.initiate_sip_call",
    "فوناج_فيديو_موديلس_ارتشيف_إنشاء_ارتشيف_ريكويست": "vonage_video.models.archive.CreateArchiveRequest",
    "فوناج_فيديو_موديلس_ارتشيف_إنشاء_ارتشيف_ريكويست_ترانسكريبتيون_فقط_فور_ينديفيدوال_ارتشيفيس": "vonage_video.models.archive.CreateArchiveRequest.transcription_only_for_individual_archives",
    "فوناج_فيديو_موديلس_ارتشيف_إنشاء_ارتشيف_ريكويست_فاليدات_اوديو_ور_فيديو": "vonage_video.models.archive.CreateArchiveRequest.validate_audio_or_video",
    "فوناج_فيديو_موديلس_ارتشيف_إنشاء_ارتشيف_ريكويست_نو_لياوت_ور_ريسولوتيون_فور_ينديفيدوال_ارتشيفيس": "vonage_video.models.archive.CreateArchiveRequest.no_layout_or_resolution_for_individual_archives",
    "فوناج_فيديو_موديلس_ارتشيف_ارتشيف": "vonage_video.models.archive.Archive",
    "فوناج_فيديو_موديلس_ارتشيف_ترانسكريبتيون": "vonage_video.models.archive.Transcription",
    "فوناج_فيديو_موديلس_ارتشيف_قائمة_ارتشيفيس_صفّي": "vonage_video.models.archive.ListArchivesFilter",
    "فوناج_فيديو_موديلس_اوديو_كونيكتور_اوديو_ترانسبورت_كونفيجوراتيون": "vonage_video.models.audio_connector.AudioTransportConfiguration",
    "فوناج_فيديو_موديلس_اوديو_كونيكتور_اوديو_ترانسبورت_كونفيجوراتيون_ينكودينج_موست_بي_سبيسيفيد_فور_جسون_ترانسبورت": "vonage_video.models.audio_connector.AudioTransportConfiguration.encoding_must_be_specified_for_json_transport",
    "فوناج_فيديو_موديلس_اوديو_كونيكتور_اوديو_كونيكتور_بيانات": "vonage_video.models.audio_connector.AudioConnectorData",
    "فوناج_فيديو_موديلس_اوديو_كونيكتور_اوديو_كونيكتور_خيارات": "vonage_video.models.audio_connector.AudioConnectorOptions",
    "فوناج_فيديو_موديلس_اوديو_كونيكتور_اوديو_كونيكتور_خيارات_موديل_فرّغ": "vonage_video.models.audio_connector.AudioConnectorOptions.model_dump",
    "فوناج_فيديو_موديلس_اوديو_كونيكتور_اوديو_كونيكتور_ويب_سوكيت": "vonage_video.models.audio_connector.AudioConnectorWebSocket",
    "فوناج_فيديو_موديلس_اوديو_كونيكتور_اوديو_كونيكتور_ويب_سوكيت_موديل_فرّغ": "vonage_video.models.audio_connector.AudioConnectorWebSocket.model_dump",
    "فوناج_فيديو_موديلس_برودكاست_إنشاء_برودكاست_ريكويست": "vonage_video.models.broadcast.CreateBroadcastRequest",
    "فوناج_فيديو_موديلس_برودكاست_برودكاست": "vonage_video.models.broadcast.Broadcast",
    "فوناج_فيديو_موديلس_برودكاست_برودكاست_اوتبوت_سيتينجس": "vonage_video.models.broadcast.BroadcastOutputSettings",
    "فوناج_فيديو_موديلس_برودكاست_برودكاست_اوتبوت_سيتينجس_فاليدات_اوتبوتس": "vonage_video.models.broadcast.BroadcastOutputSettings.validate_outputs",
    "فوناج_فيديو_موديلس_برودكاست_برودكاست_رتمب": "vonage_video.models.broadcast.BroadcastRtmp",
    "فوناج_فيديو_موديلس_برودكاست_برودكاست_سيتينجس": "vonage_video.models.broadcast.BroadcastSettings",
    "فوناج_فيديو_موديلس_برودكاست_برودكاست_هلس": "vonage_video.models.broadcast.BroadcastHls",
    "فوناج_فيديو_موديلس_برودكاست_برودكاست_هلس_فاليدات_لو_لاتينسي": "vonage_video.models.broadcast.BroadcastHls.validate_low_latency",
    "فوناج_فيديو_موديلس_برودكاست_برودكاست_ورلس": "vonage_video.models.broadcast.BroadcastUrls",
    "فوناج_فيديو_موديلس_برودكاست_رتمب_تدفق": "vonage_video.models.broadcast.RtmpStream",
    "فوناج_فيديو_موديلس_برودكاست_قائمة_برودكاستس_صفّي": "vonage_video.models.broadcast.ListBroadcastsFilter",
    "فوناج_فيديو_موديلس_برودكاست_هلس_سيتينجس": "vonage_video.models.broadcast.HlsSettings",
    "فوناج_فيديو_موديلس_تدفق_تدفق_لياوت": "vonage_video.models.stream.StreamLayout",
    "فوناج_فيديو_موديلس_تدفق_تدفق_لياوت_خيارات": "vonage_video.models.stream.StreamLayoutOptions",
    "فوناج_فيديو_موديلس_تدفق_تدفق_معلومات": "vonage_video.models.stream.StreamInfo",
    "فوناج_فيديو_موديلس_توكين_توكين_خيارات": "vonage_video.models.token.TokenOptions",
    "فوناج_فيديو_موديلس_توكين_توكين_خيارات_ضبط_يكسب": "vonage_video.models.token.TokenOptions.set_exp",
    "فوناج_فيديو_موديلس_توكين_توكين_خيارات_فاليدات_يكسب": "vonage_video.models.token.TokenOptions.validate_exp",
    "فوناج_فيديو_موديلس_توكين_توكين_خيارات_ينفورك_اكل_افتراضي_قيمة": "vonage_video.models.token.TokenOptions.enforce_acl_default_value",
    "فوناج_فيديو_موديلس_سيب_سيب_استدعاء": "vonage_video.models.sip.SipCall",
    "فوناج_فيديو_موديلس_سيب_سيب_اوث": "vonage_video.models.sip.SipAuth",
    "فوناج_فيديو_موديلس_سيب_سيب_خيارات": "vonage_video.models.sip.SipOptions",
    "فوناج_فيديو_موديلس_سيب_ينيتيات_سيب_ريكويست": "vonage_video.models.sip.InitiateSipRequest",
    "فوناج_فيديو_موديلس_سيجنال_سيجنال_بيانات": "vonage_video.models.signal.SignalData",
    "فوناج_فيديو_موديلس_سيسيون_سيسيون_خيارات": "vonage_video.models.session.SessionOptions",
    "فوناج_فيديو_موديلس_سيسيون_سيسيون_خيارات_ضبط_ب_2_ب_بريفيرينك": "vonage_video.models.session.SessionOptions.set_p2p_preference",
    "فوناج_فيديو_موديلس_سيسيون_سيسيون_خيارات_ضبط_ب_2_ب_بريفيرينك_يف_ارتشيف_نمط_ضبط": "vonage_video.models.session.SessionOptions.set_p2p_preference_if_archive_mode_set",
    "فوناج_فيديو_موديلس_سيسيون_فيديو_سيسيون": "vonage_video.models.session.VideoSession",
    "فوناج_فيديو_موديلس_كابتيونس_كابتيونس_بيانات": "vonage_video.models.captions.CaptionsData",
    "فوناج_فيديو_موديلس_كابتيونس_كابتيونس_خيارات": "vonage_video.models.captions.CaptionsOptions",
    "فوناج_فيديو_موديلس_كومون_أضف_تدفق_ريكويست": "vonage_video.models.common.AddStreamRequest",
    "فوناج_فيديو_موديلس_كومون_فيديو_تدفق": "vonage_video.models.common.VideoStream",
    "فوناج_فيديو_موديلس_كومون_قائمة_فيديو_صفّي": "vonage_video.models.common.ListVideoFilter",
    "فوناج_فيديو_موديلس_كومون_كومبوسيد_لياوت": "vonage_video.models.common.ComposedLayout",
    "فوناج_فيديو_موديلس_كومون_كومبوسيد_لياوت_فاليدات_ستيليشيت": "vonage_video.models.common.ComposedLayout.validate_stylesheet",
    "فوناج_فيديو_موديلس_كومون_كومبوسيد_لياوت_نوع_اند_سكرينشار_نوع": "vonage_video.models.common.ComposedLayout.type_and_screenshare_type",
    "فوناج_فيديو_موديلس_يكسبيرينك_كومبوسير_قائمة_يكسبيرينك_كومبوسيرس_صفّي": "vonage_video.models.experience_composer.ListExperienceComposersFilter",
    "فوناج_فيديو_موديلس_يكسبيرينك_كومبوسير_يكسبيرينك_كومبوسير": "vonage_video.models.experience_composer.ExperienceComposer",
    "فوناج_فيديو_موديلس_يكسبيرينك_كومبوسير_يكسبيرينك_كومبوسير_بروبيرتيس": "vonage_video.models.experience_composer.ExperienceComposerProperties",
    "فوناج_فيديو_موديلس_يكسبيرينك_كومبوسير_يكسبيرينك_كومبوسير_خيارات": "vonage_video.models.experience_composer.ExperienceComposerOptions",
    "فوناج_فيديو_موديلس_ينومس_P_2_ب_بريفيرينك": "vonage_video.models.enums.P2pPreference",
    "فوناج_فيديو_موديلس_ينومس_ارتشيف_ستاتوس": "vonage_video.models.enums.ArchiveStatus",
    "فوناج_فيديو_موديلس_ينومس_ارتشيف_نمط": "vonage_video.models.enums.ArchiveMode",
    "فوناج_فيديو_موديلس_ينومس_اوتبوت_نمط": "vonage_video.models.enums.OutputMode",
    "فوناج_فيديو_موديلس_ينومس_اوديو_ترانسبورت_ترانسبورت": "vonage_video.models.enums.AudioTransportTransport",
    "فوناج_فيديو_موديلس_ينومس_اوديو_ترانسبورت_ينكودينج": "vonage_video.models.enums.AudioTransportEncoding",
    "فوناج_فيديو_موديلس_ينومس_اوديو_عينة_معدل": "vonage_video.models.enums.AudioSampleRate",
    "فوناج_فيديو_موديلس_ينومس_تدفق_نمط": "vonage_video.models.enums.StreamMode",
    "فوناج_فيديو_موديلس_ينومس_توكين_رول": "vonage_video.models.enums.TokenRole",
    "فوناج_فيديو_موديلس_ينومس_فيديو_ريسولوتيون": "vonage_video.models.enums.VideoResolution",
    "فوناج_فيديو_موديلس_ينومس_لانجواج_كود": "vonage_video.models.enums.LanguageCode",
    "فوناج_فيديو_موديلس_ينومس_لياوت_نوع": "vonage_video.models.enums.LayoutType",
    "فوناج_فيديو_موديلس_ينومس_ميديا_نمط": "vonage_video.models.enums.MediaMode",
    "فوناج_فيديو_موديلس_ينومس_يكسبيرينك_كومبوسير_ستاتوس": "vonage_video.models.enums.ExperienceComposerStatus",
    "فوناج_فيديو_يرورس_توكين_يكسبيري_خطأ": "vonage_video.errors.TokenExpiryError",
    "فوناج_فيديو_يرورس_راوتيد_سيسيون_ريكويريد_خطأ": "vonage_video.errors.RoutedSessionRequiredError",
    "فوناج_فيديو_يرورس_سيب_خطأ": "vonage_video.errors.SipError",
    "فوناج_فيديو_يرورس_فيديو_خطأ": "vonage_video.errors.VideoError",
    "فوناج_فيديو_يرورس_لياوت_ستيليشيت_خطأ": "vonage_video.errors.LayoutStylesheetError",
    "فوناج_فيديو_يرورس_لياوت_سكرينشار_نوع_خطأ": "vonage_video.errors.LayoutScreenshareTypeError",
    "فوناج_فيديو_يرورس_نو_اوديو_ور_فيديو_خطأ": "vonage_video.errors.NoAudioOrVideoError",
    "فوناج_فيديو_يرورس_ينديفيدوال_ارتشيف_بروبيرتي_خطأ": "vonage_video.errors.IndividualArchivePropertyError",
    "فوناج_فيديو_يرورس_ينفاليد_ارتشيف_حالة_خطأ": "vonage_video.errors.InvalidArchiveStateError",
    "فوناج_فيديو_يرورس_ينفاليد_اوتبوت_خيارات_خطأ": "vonage_video.errors.InvalidOutputOptionsError",
    "فوناج_فيديو_يرورس_ينفاليد_برودكاست_حالة_خطأ": "vonage_video.errors.InvalidBroadcastStateError",
    "فوناج_فيديو_يرورس_ينفاليد_رول_خطأ": "vonage_video.errors.InvalidRoleError",
    "فوناج_فيديو_يرورس_ينفاليد_هلس_خيارات_خطأ": "vonage_video.errors.InvalidHlsOptionsError",
}

VONAGE_VIDEO_CONSTS = {
    "فوناج_فيديو_موديلس_ينومس_P_2_ب_بريفيرينك_دائماً": "vonage_video.models.enums.P2pPreference.ALWAYS",
    "فوناج_فيديو_موديلس_ينومس_P_2_ب_بريفيرينك_ديسابليد": "vonage_video.models.enums.P2pPreference.DISABLED",
    "فوناج_فيديو_موديلس_ينومس_P_2_ب_بريفيرينك_ينابليد": "vonage_video.models.enums.P2pPreference.ENABLED",
    "فوناج_فيديو_موديلس_ينومس_ارتشيف_ستاتوس_افيلابل": "vonage_video.models.enums.ArchiveStatus.AVAILABLE",
    "فوناج_فيديو_موديلس_ينومس_ارتشيف_ستاتوس_باوسيد": "vonage_video.models.enums.ArchiveStatus.PAUSED",
    "فوناج_فيديو_موديلس_ينومس_ارتشيف_ستاتوس_ديليتيد": "vonage_video.models.enums.ArchiveStatus.DELETED",
    "فوناج_فيديو_موديلس_ينومس_ارتشيف_ستاتوس_ستارتيد": "vonage_video.models.enums.ArchiveStatus.STARTED",
    "فوناج_فيديو_موديلس_ينومس_ارتشيف_ستاتوس_ستوبيد": "vonage_video.models.enums.ArchiveStatus.STOPPED",
    "فوناج_فيديو_موديلس_ينومس_ارتشيف_ستاتوس_فيليد": "vonage_video.models.enums.ArchiveStatus.FAILED",
    "فوناج_فيديو_موديلس_ينومس_ارتشيف_ستاتوس_منتهي": "vonage_video.models.enums.ArchiveStatus.EXPIRED",
    "فوناج_فيديو_موديلس_ينومس_ارتشيف_ستاتوس_وبلوديد": "vonage_video.models.enums.ArchiveStatus.UPLOADED",
    "فوناج_فيديو_موديلس_ينومس_ارتشيف_نمط_دائماً": "vonage_video.models.enums.ArchiveMode.ALWAYS",
    "فوناج_فيديو_موديلس_ينومس_ارتشيف_نمط_مانوال": "vonage_video.models.enums.ArchiveMode.MANUAL",
    "فوناج_فيديو_موديلس_ينومس_اوتبوت_نمط_كومبوسيد": "vonage_video.models.enums.OutputMode.COMPOSED",
    "فوناج_فيديو_موديلس_ينومس_اوتبوت_نمط_ينديفيدوال": "vonage_video.models.enums.OutputMode.INDIVIDUAL",
    "فوناج_فيديو_موديلس_ينومس_اوديو_ترانسبورت_ترانسبورت_JSON": "vonage_video.models.enums.AudioTransportTransport.JSON",
    "فوناج_فيديو_موديلس_ينومس_اوديو_ترانسبورت_ترانسبورت_بيناري": "vonage_video.models.enums.AudioTransportTransport.BINARY",
    "فوناج_فيديو_موديلس_ينومس_اوديو_ترانسبورت_ينكودينج_باسي64": "vonage_video.models.enums.AudioTransportEncoding.BASE64",
    "فوناج_فيديو_موديلس_ينومس_اوديو_عينة_معدل_KHZ_16": "vonage_video.models.enums.AudioSampleRate.KHZ_16",
    "فوناج_فيديو_موديلس_ينومس_اوديو_عينة_معدل_KHZ_8": "vonage_video.models.enums.AudioSampleRate.KHZ_8",
    "فوناج_فيديو_موديلس_ينومس_تدفق_نمط_AUTO": "vonage_video.models.enums.StreamMode.AUTO",
    "فوناج_فيديو_موديلس_ينومس_تدفق_نمط_مانوال": "vonage_video.models.enums.StreamMode.MANUAL",
    "فوناج_فيديو_موديلس_ينومس_توكين_رول_بوبليشير": "vonage_video.models.enums.TokenRole.PUBLISHER",
    "فوناج_فيديو_موديلس_ينومس_توكين_رول_بوبليشير_ONLY": "vonage_video.models.enums.TokenRole.PUBLISHER_ONLY",
    "فوناج_فيديو_موديلس_ينومس_توكين_رول_سوبسكريبير": "vonage_video.models.enums.TokenRole.SUBSCRIBER",
    "فوناج_فيديو_موديلس_ينومس_توكين_رول_موديراتور": "vonage_video.models.enums.TokenRole.MODERATOR",
    "فوناج_فيديو_موديلس_ينومس_لانجواج_كود_DE_DE": "vonage_video.models.enums.LanguageCode.DE_DE",
    "فوناج_فيديو_موديلس_ينومس_لانجواج_كود_EN_AU": "vonage_video.models.enums.LanguageCode.EN_AU",
    "فوناج_فيديو_موديلس_ينومس_لانجواج_كود_EN_GB": "vonage_video.models.enums.LanguageCode.EN_GB",
    "فوناج_فيديو_موديلس_ينومس_لانجواج_كود_EN_US": "vonage_video.models.enums.LanguageCode.EN_US",
    "فوناج_فيديو_موديلس_ينومس_لانجواج_كود_FR_CA": "vonage_video.models.enums.LanguageCode.FR_CA",
    "فوناج_فيديو_موديلس_ينومس_لانجواج_كود_FR_FR": "vonage_video.models.enums.LanguageCode.FR_FR",
    "فوناج_فيديو_موديلس_ينومس_لانجواج_كود_HI_IN": "vonage_video.models.enums.LanguageCode.HI_IN",
    "فوناج_فيديو_موديلس_ينومس_لانجواج_كود_IT_IT": "vonage_video.models.enums.LanguageCode.IT_IT",
    "فوناج_فيديو_موديلس_ينومس_لانجواج_كود_JA_JP": "vonage_video.models.enums.LanguageCode.JA_JP",
    "فوناج_فيديو_موديلس_ينومس_لانجواج_كود_KO_KR": "vonage_video.models.enums.LanguageCode.KO_KR",
    "فوناج_فيديو_موديلس_ينومس_لانجواج_كود_PT_BR": "vonage_video.models.enums.LanguageCode.PT_BR",
    "فوناج_فيديو_موديلس_ينومس_لانجواج_كود_TH_TH": "vonage_video.models.enums.LanguageCode.TH_TH",
    "فوناج_فيديو_موديلس_ينومس_لانجواج_كود_ZH_CN": "vonage_video.models.enums.LanguageCode.ZH_CN",
    "فوناج_فيديو_موديلس_ينومس_لياوت_نوع_BEST_FIT": "vonage_video.models.enums.LayoutType.BEST_FIT",
    "فوناج_فيديو_موديلس_ينومس_لياوت_نوع_PIP": "vonage_video.models.enums.LayoutType.PIP",
    "فوناج_فيديو_موديلس_ينومس_لياوت_نوع_فيرتيكال_بريسينتاتيون": "vonage_video.models.enums.LayoutType.VERTICAL_PRESENTATION",
    "فوناج_فيديو_موديلس_ينومس_لياوت_نوع_كوستوم": "vonage_video.models.enums.LayoutType.CUSTOM",
    "فوناج_فيديو_موديلس_ينومس_لياوت_نوع_هوريزونتال_بريسينتاتيون": "vonage_video.models.enums.LayoutType.HORIZONTAL_PRESENTATION",
    "فوناج_فيديو_موديلس_ينومس_ميديا_نمط_راوتيد": "vonage_video.models.enums.MediaMode.ROUTED",
    "فوناج_فيديو_موديلس_ينومس_ميديا_نمط_ريليد": "vonage_video.models.enums.MediaMode.RELAYED",
    "فوناج_فيديو_موديلس_ينومس_يكسبيرينك_كومبوسير_ستاتوس_ستارتيد": "vonage_video.models.enums.ExperienceComposerStatus.STARTED",
    "فوناج_فيديو_موديلس_ينومس_يكسبيرينك_كومبوسير_ستاتوس_ستارتينج": "vonage_video.models.enums.ExperienceComposerStatus.STARTING",
    "فوناج_فيديو_موديلس_ينومس_يكسبيرينك_كومبوسير_ستاتوس_ستوبيد": "vonage_video.models.enums.ExperienceComposerStatus.STOPPED",
    "فوناج_فيديو_موديلس_ينومس_يكسبيرينك_كومبوسير_ستاتوس_فيليد": "vonage_video.models.enums.ExperienceComposerStatus.FAILED",
}

IMPORT_MODULES = ['vonage_video', 'vonage_video.errors', 'vonage_video.models.archive', 'vonage_video.models.audio_connector', 'vonage_video.models.broadcast', 'vonage_video.models.captions', 'vonage_video.models.common', 'vonage_video.models.enums', 'vonage_video.models.experience_composer', 'vonage_video.models.session', 'vonage_video.models.signal', 'vonage_video.models.sip', 'vonage_video.models.stream', 'vonage_video.models.token', 'vonage_video.video']
IMPORT_CHECK = r"(?<![\w.])(?:vonage_video)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VONAGE_VIDEO_HELP = [
    "# vonage_video - مكتبة vonage_video للغة APL",
]

_VONAGE_VIDEO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _vonage_video_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VONAGE_VIDEO_CONSTS:
        return VONAGE_VIDEO_CONSTS[word]
    if word in VONAGE_VIDEO_FUNCS:
        return VONAGE_VIDEO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VONAGE_VIDEO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VONAGE_VIDEO_TOKEN.sub(_vonage_video_replace, text)
