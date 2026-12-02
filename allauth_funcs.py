"""مولّد تلقائياً — مكتبة allauth لـ APL.

مصادقة جانغو.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية allauth، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ALLAUTH_FUNCS = {
    "أول_أوث_اب_سيتينجس_اب_سيتينجس": "allauth.app_settings.AppSettings",
    "أول_أوث_اكاونت_اب_سيتينجس_اب_سيتينجس": "allauth.account.app_settings.AppSettings",
    "أول_أوث_اكاونت_ابس_اكاونت_إعداد": "allauth.account.apps.AccountConfig",
    "أول_أوث_اكاونت_ابس_اكاونت_إعداد_ريدي": "allauth.account.apps.AccountConfig.ready",
    "أول_أوث_اكاونت_تشيكس_ادابتير_تشيك": "allauth.account.checks.adapter_check",
    "أول_أوث_اكاونت_تشيكس_سيتينجس_تشيك": "allauth.account.checks.settings_check",
    "أول_أوث_اكاونت_ميجراتيونس_0001_ينيتيال_ميجراتيون": "allauth.account.migrations.0001_initial.Migration",
    "أول_أوث_اكاونت_ميجراتيونس_0002_يميل_أقصى_طول_ميجراتيون": "allauth.account.migrations.0002_email_max_length.Migration",
    "أول_أوث_اكاونت_ميجراتيونس_0003_التير_يميلادريس_إنشاء_فريد_فيريفيد_يميل_ميجراتيون": "allauth.account.migrations.0003_alter_emailaddress_create_unique_verified_email.Migration",
    "أول_أوث_اكاونت_ميجراتيونس_0004_التير_يميلادريس_أسقط_فريد_يميل_ميجراتيون": "allauth.account.migrations.0004_alter_emailaddress_drop_unique_email.Migration",
    "أول_أوث_اكاونت_ميجراتيونس_0005_يميلادريس_يدكس_وبير_يميل_ميجراتيون": "allauth.account.migrations.0005_emailaddress_idx_upper_email.Migration",
    "أول_أوث_اكاونت_ميجراتيونس_0006_يميلادريس_لوير_فورواردس": "allauth.account.migrations.0006_emailaddress_lower.forwards",
    "أول_أوث_اكاونت_ميجراتيونس_0006_يميلادريس_لوير_ميجراتيون": "allauth.account.migrations.0006_emailaddress_lower.Migration",
    "أول_أوث_اكاونت_ميجراتيونس_0007_يميلادريس_يدكس_يميل_ميجراتيون": "allauth.account.migrations.0007_emailaddress_idx_email.Migration",
    "أول_أوث_اكاونت_ميجراتيونس_0008_يميلادريس_فريد_بريماري_يميل_فيكسوب_فورواردس": "allauth.account.migrations.0008_emailaddress_unique_primary_email_fixup.forwards",
    "أول_أوث_اكاونت_ميجراتيونس_0008_يميلادريس_فريد_بريماري_يميل_فيكسوب_ميجراتيون": "allauth.account.migrations.0008_emailaddress_unique_primary_email_fixup.Migration",
    "أول_أوث_اكاونت_ميجراتيونس_0009_يميلادريس_فريد_بريماري_يميل_ميجراتيون": "allauth.account.migrations.0009_emailaddress_unique_primary_email.Migration",
    "أول_أوث_تيمبلاتيتاجس_الاوث_بارس_تاج": "allauth.templatetags.allauth.parse_tag",
    "أول_أوث_تيمبلاتيتاجس_الاوث_دو_سلوت": "allauth.templatetags.allauth.do_slot",
    "أول_أوث_تيمبلاتيتاجس_الاوث_دو_سيتفار": "allauth.templatetags.allauth.do_setvar",
    "أول_أوث_تيمبلاتيتاجس_الاوث_دو_يليمينت": "allauth.templatetags.allauth.do_element",
    "أول_أوث_تيمبلاتيتاجس_الاوث_سلوت_نود": "allauth.templatetags.allauth.SlotNode",
    "أول_أوث_تيمبلاتيتاجس_الاوث_سلوت_نود_ريندير": "allauth.templatetags.allauth.SlotNode.render",
    "أول_أوث_تيمبلاتيتاجس_الاوث_ضبط_فار_نود": "allauth.templatetags.allauth.SetVarNode",
    "أول_أوث_تيمبلاتيتاجس_الاوث_ضبط_فار_نود_ريندير": "allauth.templatetags.allauth.SetVarNode.render",
    "أول_أوث_تيمبلاتيتاجس_الاوث_يليمينت_نود": "allauth.templatetags.allauth.ElementNode",
    "أول_أوث_تيمبلاتيتاجس_الاوث_يليمينت_نود_ريندير": "allauth.templatetags.allauth.ElementNode.render",
    "أول_أوث_ديكوراتورس_معدل_حد": "allauth.decorators.rate_limit",
    "أول_أوث_سوسيالاكاونت_اب_سيتينجس_اب_سيتينجس": "allauth.socialaccount.app_settings.AppSettings",
    "أول_أوث_سوسيالاكاونت_ابس_سوسيال_اكاونت_إعداد": "allauth.socialaccount.apps.SocialAccountConfig",
    "أول_أوث_سوسيالاكاونت_ابس_سوسيال_اكاونت_إعداد_ريدي": "allauth.socialaccount.apps.SocialAccountConfig.ready",
    "أول_أوث_سوسيالاكاونت_بروفيديرس_ابل_ابل_سيسيون_جلب_ابل_سيسيون": "allauth.socialaccount.providers.apple.apple_session.get_apple_session",
    "أول_أوث_سوسيالاكاونت_بروفيديرس_بروفيدير_ريجيستري": "allauth.socialaccount.providers.ProviderRegistry",
    "أول_أوث_سوسيالاكاونت_بروفيديرس_بروفيدير_ريجيستري_اس_تشويسيس": "allauth.socialaccount.providers.ProviderRegistry.as_choices",
    "أول_أوث_سوسيالاكاونت_بروفيديرس_بروفيدير_ريجيستري_جلب_كلاس": "allauth.socialaccount.providers.ProviderRegistry.get_class",
    "أول_أوث_سوسيالاكاونت_بروفيديرس_بروفيدير_ريجيستري_جلب_كلاس_قائمة": "allauth.socialaccount.providers.ProviderRegistry.get_class_list",
    "أول_أوث_سوسيالاكاونت_بروفيديرس_بروفيدير_ريجيستري_حمّل": "allauth.socialaccount.providers.ProviderRegistry.load",
    "أول_أوث_سوسيالاكاونت_بروفيديرس_بروفيدير_ريجيستري_ريجيستير": "allauth.socialaccount.providers.ProviderRegistry.register",
    "أول_أوث_سوسيالاكاونت_بروفيديرس_تيكتوك_سكوب_تيك_توك_سكوب": "allauth.socialaccount.providers.tiktok.scope.TikTokScope",
    "أول_أوث_سوسيالاكاونت_بروفيديرس_سنابتشات_كونستانتس_سكوب": "allauth.socialaccount.providers.snapchat.constants.Scope",
    "أول_أوث_سوسيالاكاونت_بروفيديرس_فاسيبوك_فورمس_فاسيبوك_كونيكت_فورم": "allauth.socialaccount.providers.facebook.forms.FacebookConnectForm",
    "أول_أوث_سوسيالاكاونت_بروفيديرس_فاسيبوك_لغة_جلب_افتراضي_لغة_كالابل": "allauth.socialaccount.providers.facebook.locale.get_default_locale_callable",
    "أول_أوث_سوسيالاكاونت_بروفيديرس_وبينيد_فورمس_لوجين_فورم": "allauth.socialaccount.providers.openid.forms.LoginForm",
    "أول_أوث_سوسيالاكاونت_بروفيديرس_وبينيد_ميجراتيونس_0001_ينيتيال_ميجراتيون": "allauth.socialaccount.providers.openid.migrations.0001_initial.Migration",
    "أول_أوث_سوسيالاكاونت_بروفيديرس_وث_2_وتيلس_جينيرات_كود_تشالينج": "allauth.socialaccount.providers.oauth2.utils.generate_code_challenge",
    "أول_أوث_سوسيالاكاونت_بروفيديرس_وث_2_ورلس_افتراضي_ورلباتيرنس": "allauth.socialaccount.providers.oauth2.urls.default_urlpatterns",
    "أول_أوث_سوسيالاكاونت_بروفيديرس_وث_وث_1_اوث_O_اوث_1": "allauth.socialaccount.providers.oauth.oauth1_auth.OAuth1",
    "أول_أوث_سوسيالاكاونت_بروفيديرس_وث_ورلس_افتراضي_ورلباتيرنس": "allauth.socialaccount.providers.oauth.urls.default_urlpatterns",
    "أول_أوث_سوسيالاكاونت_تشيكس_سيتينجس_تشيك": "allauth.socialaccount.checks.settings_check",
    "أول_أوث_سوسيالاكاونت_سيسيونس_لوجين_سيسيون": "allauth.socialaccount.sessions.LoginSession",
    "أول_أوث_سوسيالاكاونت_سيسيونس_لوجين_سيسيون_احذف": "allauth.socialaccount.sessions.LoginSession.delete",
    "أول_أوث_سوسيالاكاونت_سيسيونس_لوجين_سيسيون_ساف": "allauth.socialaccount.sessions.LoginSession.save",
    "أول_أوث_سوسيالاكاونت_ميجراتيونس_0002_توكين_أقصى_لينجثس_ميجراتيون": "allauth.socialaccount.migrations.0002_token_max_lengths.Migration",
    "أول_أوث_سوسيالاكاونت_ميجراتيونس_0003_يكسترا_بيانات_افتراضي_قاموس_ميجراتيون": "allauth.socialaccount.migrations.0003_extra_data_default_dict.Migration",
    "أول_أوث_سوسيالاكاونت_ميجراتيونس_0004_اب_بروفيدير_يد_سيتينجس_ميجراتيون": "allauth.socialaccount.migrations.0004_app_provider_id_settings.Migration",
    "أول_أوث_سوسيالاكاونت_ميجراتيونس_0005_سوسيالتوكين_نولابل_اب_ميجراتيون": "allauth.socialaccount.migrations.0005_socialtoken_nullable_app.Migration",
    "أول_أوث_سوسيالاكاونت_ميجراتيونس_0006_التير_سوسيالاكاونت_يكسترا_بيانات_ميجراتيون": "allauth.socialaccount.migrations.0006_alter_socialaccount_extra_data.Migration",
    "أول_أوث_كور_راتيليميت_استهلك": "allauth.core.ratelimit.consume",
    "أول_أوث_كور_راتيليميت_استهلك_ور_429": "allauth.core.ratelimit.consume_or_429",
    "أول_أوث_كور_راتيليميت_امسح": "allauth.core.ratelimit.clear",
    "أول_أوث_كور_كونتيكست_ريكويست_كونتيكست": "allauth.core.context.request_context",
    "أول_أوث_كور_يكسيبتيونس_ريوثينتيكاتيون_ريكويريد": "allauth.core.exceptions.ReauthenticationRequired",
    "أول_أوث_كور_يكسيبتيونس_سيجنوب_كلوسيد_استثناء": "allauth.core.exceptions.SignupClosedException",
    "أول_أوث_كور_يكسيبتيونس_معدل_ليميتيد": "allauth.core.exceptions.RateLimited",
    "أول_أوث_كور_يكسيبتيونس_يميديات_هتب_ريسبونس": "allauth.core.exceptions.ImmediateHttpResponse",
    "أول_أوث_كور_ينتيرنال_ادابتير_أساس_ادابتير": "allauth.core.internal.adapter.BaseAdapter",
    "أول_أوث_كور_ينتيرنال_ادابتير_أساس_ادابتير_فاليداتيون_خطأ": "allauth.core.internal.adapter.BaseAdapter.validation_error",
    "أول_أوث_كور_ينتيرنال_جوكيت_جوك_ثومبرينت": "allauth.core.internal.jwkkit.jwk_thumbprint",
    "أول_أوث_كور_ينتيرنال_جوكيت_حمّل_بيم": "allauth.core.internal.jwkkit.load_pem",
    "أول_أوث_كور_ينتيرنال_جوكيت_حمّل_جوك_فروم_بيم": "allauth.core.internal.jwkkit.load_jwk_from_pem",
    "أول_أوث_كور_ينتيرنال_داتاكيت_بارس_منطقي_سافيلي": "allauth.core.internal.datakit.parse_bool_safely",
    "أول_أوث_كور_ينتيرنال_ديفيريد_كسول_مودول": "allauth.core.internal.deferred.LazyModule",
    "أول_أوث_كور_ينتيرنال_راتيليميت_ابلي_معدل": "allauth.core.internal.ratelimit.apply_rate",
    "أول_أوث_كور_ينتيرنال_راتيليميت_استهلك": "allauth.core.internal.ratelimit.consume",
    "أول_أوث_كور_ينتيرنال_راتيليميت_استهلك_ور_429": "allauth.core.internal.ratelimit.consume_or_429",
    "أول_أوث_كور_ينتيرنال_راتيليميت_امسح": "allauth.core.internal.ratelimit.clear",
    "أول_أوث_كور_ينتيرنال_راتيليميت_بارس_دوراتيون": "allauth.core.internal.ratelimit.parse_duration",
    "أول_أوث_كور_ينتيرنال_راتيليميت_بارس_راتيس": "allauth.core.internal.ratelimit.parse_rates",
    "أول_أوث_كور_ينتيرنال_راتيليميت_بارس_معدل": "allauth.core.internal.ratelimit.parse_rate",
    "أول_أوث_كور_ينتيرنال_راتيليميت_ترونكات_يب": "allauth.core.internal.ratelimit.truncate_ip",
    "أول_أوث_كور_ينتيرنال_راتيليميت_جلب_ذاكرة_مؤقتة_مفتاح": "allauth.core.internal.ratelimit.get_cache_key",
    "أول_أوث_كور_ينتيرنال_راتيليميت_جلب_راتيس": "allauth.core.internal.ratelimit.get_rates",
    "أول_أوث_كور_ينتيرنال_راتيليميت_جلب_يب": "allauth.core.internal.ratelimit.get_ip",
    "أول_أوث_كور_ينتيرنال_راتيليميت_ذاكرة_مؤقتة_قفل": "allauth.core.internal.ratelimit.cache_lock",
    "أول_أوث_كور_ينتيرنال_راتيليميت_ريسبوند_429": "allauth.core.internal.ratelimit.respond_429",
    "أول_أوث_كور_ينتيرنال_راتيليميت_سينجل_معدل_حد_وساج": "allauth.core.internal.ratelimit.SingleRateLimitUsage",
    "أول_أوث_كور_ينتيرنال_راتيليميت_سينجل_معدل_حد_وساج_رولباك": "allauth.core.internal.ratelimit.SingleRateLimitUsage.rollback",
    "أول_أوث_كور_ينتيرنال_راتيليميت_مزخرف": "allauth.core.internal.ratelimit.decorator",
    "أول_أوث_كور_ينتيرنال_راتيليميت_معدل": "allauth.core.internal.ratelimit.Rate",
    "أول_أوث_كور_ينتيرنال_راتيليميت_معدل_حد_وساج": "allauth.core.internal.ratelimit.RateLimitUsage",
    "أول_أوث_كور_ينتيرنال_راتيليميت_معدل_حد_وساج_رولباك": "allauth.core.internal.ratelimit.RateLimitUsage.rollback",
    "أول_أوث_كور_ينتيرنال_راتيليميت_هاندلير_429": "allauth.core.internal.ratelimit.handler429",
    "أول_أوث_كور_ينتيرنال_كريبتوكيت_جينيرات_وسير_كود": "allauth.core.internal.cryptokit.generate_user_code",
    "أول_أوث_كور_ينتيرنال_كريبتوكيت_كومبار_ديجيست_سافيلي": "allauth.core.internal.cryptokit.compare_digest_safely",
    "أول_أوث_كور_ينتيرنال_كريبتوكيت_كومبار_وسير_كود": "allauth.core.internal.cryptokit.compare_user_code",
    "أول_أوث_كور_ينتيرنال_كريبتوكيت_نورماليز_وسير_كود": "allauth.core.internal.cryptokit.normalize_user_code",
    "أول_أوث_كور_ينتيرنال_كريبتوكيت_وسير_كود_فورمات": "allauth.core.internal.cryptokit.UserCodeFormat",
    "أول_أوث_كور_ينتيرنال_موديلكيت_ديسيرياليز_ينستانك": "allauth.core.internal.modelkit.deserialize_instance",
    "أول_أوث_كور_ينتيرنال_موديلكيت_سيرياليز_ينستانك": "allauth.core.internal.modelkit.serialize_instance",
    "أول_أوث_كور_ينتيرنال_ورلكيت_سكريبت_اوار_ريسولف": "allauth.core.internal.urlkit.script_aware_resolve",
    "أول_أوث_مفا_اب_سيتينجس_اب_سيتينجس": "allauth.mfa.app_settings.AppSettings",
    "أول_أوث_مفا_ابس_MFA_إعداد": "allauth.mfa.apps.MFAConfig",
    "أول_أوث_مفا_ابس_MFA_إعداد_ريدي": "allauth.mfa.apps.MFAConfig.ready",
    "أول_أوث_مفا_تشيكس_سيتينجس_تشيك": "allauth.mfa.checks.settings_check",
    "أول_أوث_مفا_ميجراتيونس_0001_ينيتيال_ميجراتيون": "allauth.mfa.migrations.0001_initial.Migration",
    "أول_أوث_مفا_ميجراتيونس_0002_اوثينتيكاتور_تيميستامبس_ميجراتيون": "allauth.mfa.migrations.0002_authenticator_timestamps.Migration",
    "أول_أوث_مفا_ميجراتيونس_0003_اوثينتيكاتور_نوع_ونيق_ميجراتيون": "allauth.mfa.migrations.0003_authenticator_type_uniq.Migration",
    "أول_أوث_مفا_ينتيرنال_كونستانتس_لوجين_ستاج_مفتاح": "allauth.mfa.internal.constants.LoginStageKey",
    "أول_أوث_هيدليس_اب_سيتينجس_اب_سيتينجس": "allauth.headless.app_settings.AppSettings",
    "أول_أوث_هيدليس_ابس_هيدليس_إعداد": "allauth.headless.apps.HeadlessConfig",
    "أول_أوث_هيدليس_ابس_هيدليس_إعداد_ريدي": "allauth.headless.apps.HeadlessConfig.ready",
    "أول_أوث_هيدليس_تشيكس_سيتينجس_تشيك": "allauth.headless.checks.settings_check",
    "أول_أوث_هيدليس_توكينس_ستراتيجيس_أساس_مجرد_توكين_ستراتيجي": "allauth.headless.tokens.strategies.base.AbstractTokenStrategy",
    "أول_أوث_هيدليس_توكينس_ستراتيجيس_أساس_مجرد_توكين_ستراتيجي_إنشاء_اكسيس_توكين": "allauth.headless.tokens.strategies.base.AbstractTokenStrategy.create_access_token",
    "أول_أوث_هيدليس_توكينس_ستراتيجيس_أساس_مجرد_توكين_ستراتيجي_إنشاء_اكسيس_توكين_بيلود": "allauth.headless.tokens.strategies.base.AbstractTokenStrategy.create_access_token_payload",
    "أول_أوث_هيدليس_توكينس_ستراتيجيس_أساس_مجرد_توكين_ستراتيجي_إنشاء_سيسيون_توكين": "allauth.headless.tokens.strategies.base.AbstractTokenStrategy.create_session_token",
    "أول_أوث_هيدليس_توكينس_ستراتيجيس_أساس_مجرد_توكين_ستراتيجي_جلب_سيسيون_توكين": "allauth.headless.tokens.strategies.base.AbstractTokenStrategy.get_session_token",
    "أول_أوث_هيدليس_توكينس_ستراتيجيس_أساس_مجرد_توكين_ستراتيجي_ريفريش_توكين": "allauth.headless.tokens.strategies.base.AbstractTokenStrategy.refresh_token",
    "أول_أوث_هيدليس_توكينس_ستراتيجيس_أساس_مجرد_توكين_ستراتيجي_لوكوب_سيسيون": "allauth.headless.tokens.strategies.base.AbstractTokenStrategy.lookup_session",
    "أول_أوث_هيدليس_توكينس_ستراتيجيس_أساس_مجرد_توكين_ستراتيجي_وبينابي_سبيك": "allauth.headless.tokens.strategies.base.AbstractTokenStrategy.openapi_spec",
    "أول_أوث_وتيلس_بويلد_ابسولوت_وري": "allauth.utils.build_absolute_uri",
    "أول_أوث_وتيلس_جلب_ريكويست_بارام": "allauth.utils.get_request_param",
    "أول_أوث_وتيلس_جلب_سيتينج": "allauth.utils.get_setting",
    "أول_أوث_وتيلس_جلب_فورم_كلاس": "allauth.utils.get_form_class",
    "أول_أوث_وتيلس_جلب_وسيرنام_أقصى_طول": "allauth.utils.get_username_max_length",
    "أول_أوث_وتيلس_جينيرات_فريد_وسيرنام": "allauth.utils.generate_unique_username",
    "أول_أوث_وتيلس_جينيرات_وسيرنام_كانديدات": "allauth.utils.generate_username_candidate",
    "أول_أوث_وتيلس_جينيرات_وسيرنام_كانديداتيس": "allauth.utils.generate_username_candidates",
    "أول_أوث_وتيلس_ضبط_فورم_فيلد_وردير": "allauth.utils.set_form_field_order",
    "أول_أوث_وتيلس_يمبورت_اتريبوت": "allauth.utils.import_attribute",
    "أول_أوث_وتيلس_يمبورت_كالابل": "allauth.utils.import_callable",
    "أول_أوث_وسيرسيسيونس_اب_سيتينجس_اب_سيتينجس": "allauth.usersessions.app_settings.AppSettings",
    "أول_أوث_وسيرسيسيونس_ابس_وسير_سيسيونس_إعداد": "allauth.usersessions.apps.UserSessionsConfig",
    "أول_أوث_وسيرسيسيونس_ابس_وسير_سيسيونس_إعداد_ريدي": "allauth.usersessions.apps.UserSessionsConfig.ready",
    "أول_أوث_وسيرسيسيونس_ادابتير_افتراضي_وسير_سيسيونس_ادابتير": "allauth.usersessions.adapter.DefaultUserSessionsAdapter",
    "أول_أوث_وسيرسيسيونس_ادابتير_افتراضي_وسير_سيسيونس_ادابتير_نهاية_سيسيونس": "allauth.usersessions.adapter.DefaultUserSessionsAdapter.end_sessions",
    "أول_أوث_وسيرسيسيونس_ادابتير_جلب_ادابتير": "allauth.usersessions.adapter.get_adapter",
    "أول_أوث_وسيرسيسيونس_ميجراتيونس_0001_ينيتيال_ميجراتيون": "allauth.usersessions.migrations.0001_initial.Migration",
    "أول_أوث_وسيرسيسيونس_ميدليوار_وسير_سيسيونس_ميدليوار": "allauth.usersessions.middleware.UserSessionsMiddleware",
    "أول_أوث_وسيرسيسيونس_ينتيرنال_وسيرسيسيونكيت_تراك_اكتيفيتي": "allauth.usersessions.internal.usersessionkit.track_activity",
    "أول_أوث_يدب_ويدك_اب_سيتينجس_اب_سيتينجس": "allauth.idp.oidc.app_settings.AppSettings",
    "أول_أوث_يدب_ويدك_ابس_OIDC_إعداد": "allauth.idp.oidc.apps.OIDCConfig",
    "أول_أوث_يدب_ويدك_ميجراتيونس_0002_كلينت_افتراضي_سكوبيس_ميجراتيون": "allauth.idp.oidc.migrations.0002_client_default_scopes.Migration",
    "أول_أوث_يدب_ويدك_ميجراتيونس_0003_كلينت_الو_وري_ويلدكاردس_ميجراتيون": "allauth.idp.oidc.migrations.0003_client_allow_uri_wildcards.Migration",
    "أول_أوث_يدب_ويدك_ينتيرنال_بريفات_مفاتيح_بيك_سيجنينج_مفتاح": "allauth.idp.oidc.internal.private_keys.pick_signing_key",
    "أول_أوث_يدب_ويدك_ينتيرنال_بريفات_مفاتيح_صفّي_مفاتيح": "allauth.idp.oidc.internal.private_keys.filter_keys",
    "أول_أوث_يدب_ويدك_ينتيرنال_وثليب_وتيلس_جلب_فاليداتور_كونتيكست": "allauth.idp.oidc.internal.oauthlib.utils.get_validator_context",
    "أول_أوث_يدب_ويدك_ينتيرنال_وثليب_وتيلس_جلب_وري": "allauth.idp.oidc.internal.oauthlib.utils.get_uri",
    "أول_أوث_يدب_ويدك_ينتيرنال_وثليب_وتيلس_ريسبوند_جسون_خطأ": "allauth.idp.oidc.internal.oauthlib.utils.respond_json_error",
    "أول_أوث_يدب_ويدك_ينتيرنال_وثليب_وتيلس_ريسبوند_هتمل_خطأ": "allauth.idp.oidc.internal.oauthlib.utils.respond_html_error",
    "أول_أوث_يدب_ويدك_ينتيرنال_وثليب_وتيلس_فاليداتور_كونتيكست": "allauth.idp.oidc.internal.oauthlib.utils.ValidatorContext",
    "أول_أوث_يدب_ويدك_ينتيرنال_وثليب_وتيلس_كونفيرت_ريسبونس": "allauth.idp.oidc.internal.oauthlib.utils.convert_response",
    "أول_أوث_يدب_ويدك_ينتيرنال_وثليب_وتيلس_يكستراكت_بارامس": "allauth.idp.oidc.internal.oauthlib.utils.extract_params",
    "أول_أوث_يدب_ويدك_ينتيرنال_وثليب_وتيلس_يكستراكت_هيديرس": "allauth.idp.oidc.internal.oauthlib.utils.extract_headers",
}

ALLAUTH_CONSTS = {
    "أول_أوث_اكاونت_ميجراتيونس_0001_ينيتيال_فريد_EMAIL": "allauth.account.migrations.0001_initial.UNIQUE_EMAIL",
    "أول_أوث_اكاونت_ميجراتيونس_0002_يميل_أقصى_طول_EMAIL_MAX_طول": "allauth.account.migrations.0002_email_max_length.EMAIL_MAX_LENGTH",
    "أول_أوث_اكاونت_ميجراتيونس_0002_يميل_أقصى_طول_فريد_EMAIL": "allauth.account.migrations.0002_email_max_length.UNIQUE_EMAIL",
    "أول_أوث_اكاونت_ميجراتيونس_0004_التير_يميلادريس_أسقط_فريد_يميل_EMAIL_MAX_طول": "allauth.account.migrations.0004_alter_emailaddress_drop_unique_email.EMAIL_MAX_LENGTH",
    "أول_أوث_اكاونت_ميجراتيونس_0007_يميلادريس_يدكس_يميل_EMAIL_MAX_طول": "allauth.account.migrations.0007_emailaddress_idx_email.EMAIL_MAX_LENGTH",
    "أول_أوث_تيمبلاتيتاجس_الاوث_SLOTS_كونتيكست_KEY": "allauth.templatetags.allauth.SLOTS_CONTEXT_KEY",
    "أول_أوث_تيمبلاتيتاجس_الاوث_لياوت_كونتيكست_KEY": "allauth.templatetags.allauth.LAYOUT_CONTEXT_KEY",
    "أول_أوث_سوسيالاكاونت_بروفيديرس_ابل_ابل_سيسيون_APPLE_سيسيون_كوكي_NAME": "allauth.socialaccount.providers.apple.apple_session.APPLE_SESSION_COOKIE_NAME",
    "أول_أوث_سوسيالاكاونت_بروفيديرس_باتريون_كونستانتس_API_URL": "allauth.socialaccount.providers.patreon.constants.API_URL",
    "أول_أوث_سوسيالاكاونت_بروفيديرس_باتريون_كونستانتس_API_فيرسيون": "allauth.socialaccount.providers.patreon.constants.API_VERSION",
    "أول_أوث_سوسيالاكاونت_بروفيديرس_باتريون_كونستانتس_USE_API_V2": "allauth.socialaccount.providers.patreon.constants.USE_API_V2",
    "أول_أوث_سوسيالاكاونت_بروفيديرس_باتريون_كونستانتس_بروفيدير_ID": "allauth.socialaccount.providers.patreon.constants.PROVIDER_ID",
    "أول_أوث_سوسيالاكاونت_بروفيديرس_سنابتشات_كونستانتس_بروفيدير_ID": "allauth.socialaccount.providers.snapchat.constants.PROVIDER_ID",
    "أول_أوث_سوسيالاكاونت_بروفيديرس_سنابتشات_كونستانتس_سكوب_بيتموجي": "allauth.socialaccount.providers.snapchat.constants.Scope.BITMOJI",
    "أول_أوث_سوسيالاكاونت_بروفيديرس_سنابتشات_كونستانتس_سكوب_ديسبلي_NAME": "allauth.socialaccount.providers.snapchat.constants.Scope.DISPLAY_NAME",
    "أول_أوث_سوسيالاكاونت_بروفيديرس_سنابتشات_كونستانتس_سكوب_يكستيرنال_ID": "allauth.socialaccount.providers.snapchat.constants.Scope.EXTERNAL_ID",
    "أول_أوث_سوسيالاكاونت_بروفيديرس_فاسيبوك_كونستانتس_GRAPH_API_URL": "allauth.socialaccount.providers.facebook.constants.GRAPH_API_URL",
    "أول_أوث_سوسيالاكاونت_بروفيديرس_فاسيبوك_كونستانتس_GRAPH_API_فيرسيون": "allauth.socialaccount.providers.facebook.constants.GRAPH_API_VERSION",
    "أول_أوث_سوسيالاكاونت_بروفيديرس_فاسيبوك_كونستانتس_NONCE_سيسيون_KEY": "allauth.socialaccount.providers.facebook.constants.NONCE_SESSION_KEY",
    "أول_أوث_سوسيالاكاونت_بروفيديرس_فاسيبوك_كونستانتس_NONCE_طول": "allauth.socialaccount.providers.facebook.constants.NONCE_LENGTH",
    "أول_أوث_سوسيالاكاونت_بروفيديرس_فاسيبوك_كونستانتس_بروفيدير_ID": "allauth.socialaccount.providers.facebook.constants.PROVIDER_ID",
    "أول_أوث_سوسيالاكاونت_بروفيديرس_فكسا_كونستانتس_FXA_OAUTH_يندبوينت": "allauth.socialaccount.providers.fxa.constants.FXA_OAUTH_ENDPOINT",
    "أول_أوث_سوسيالاكاونت_بروفيديرس_فكسا_كونستانتس_FXA_بروفيل_يندبوينت": "allauth.socialaccount.providers.fxa.constants.FXA_PROFILE_ENDPOINT",
    "أول_أوث_سوسيالاكاونت_بروفيديرس_فكسا_كونستانتس_بروفيدير_ID": "allauth.socialaccount.providers.fxa.constants.PROVIDER_ID",
    "أول_أوث_سوسيالاكاونت_بروفيديرس_وث_وث_1_اوث_سيجناتور_HMAC": "allauth.socialaccount.providers.oauth.oauth1_auth.SIGNATURE_HMAC",
    "أول_أوث_سوسيالاكاونت_بروفيديرس_وث_وث_1_اوث_سيجناتور_TYPE_AUTH_هيدير": "allauth.socialaccount.providers.oauth.oauth1_auth.SIGNATURE_TYPE_AUTH_HEADER",
    "أول_أوث_سوسيالاكاونت_بروفيديرس_وث_وث_1_اوث_سيجناتور_TYPE_BODY": "allauth.socialaccount.providers.oauth.oauth1_auth.SIGNATURE_TYPE_BODY",
    "أول_أوث_سوسيالاكاونت_بروفيديرس_وث_وث_1_اوث_كونتينت_TYPE_FORM_ورلينكوديد": "allauth.socialaccount.providers.oauth.oauth1_auth.CONTENT_TYPE_FORM_URLENCODED",
    "أول_أوث_سوسيالاكاونت_بروفيديرس_وث_وث_1_اوث_كونتينت_TYPE_MULTI_PART": "allauth.socialaccount.providers.oauth.oauth1_auth.CONTENT_TYPE_MULTI_PART",
    "أول_أوث_كور_ينتيرنال_ديفيريد_TYPE_تشيكينج": "allauth.core.internal.deferred.TYPE_CHECKING",
    "أول_أوث_كور_ينتيرنال_راتيليميت_CACHE_LOCK_MAX_RETRY_ينتيرفال": "allauth.core.internal.ratelimit.CACHE_LOCK_MAX_RETRY_INTERVAL",
    "أول_أوث_كور_ينتيرنال_راتيليميت_CACHE_LOCK_RETRY_ينتيرفال": "allauth.core.internal.ratelimit.CACHE_LOCK_RETRY_INTERVAL",
    "أول_أوث_كور_ينتيرنال_راتيليميت_CACHE_LOCK_WAIT_مهلة": "allauth.core.internal.ratelimit.CACHE_LOCK_WAIT_TIMEOUT",
    "أول_أوث_كور_ينتيرنال_راتيليميت_CACHE_LOCK_مهلة": "allauth.core.internal.ratelimit.CACHE_LOCK_TIMEOUT",
    "أول_أوث_كور_ينتيرنال_موديلكيت_سيرياليزيد_DB_FIELD_بريفيكس": "allauth.core.internal.modelkit.SERIALIZED_DB_FIELD_PREFIX",
    "أول_أوث_مفا_ينتيرنال_كونستانتس_لوجين_ستاج_مفتاح_MFA_TRUST": "allauth.mfa.internal.constants.LoginStageKey.MFA_TRUST",
    "أول_أوث_مفا_ينتيرنال_كونستانتس_لوجين_ستاج_مفتاح_MFA_اوثينتيكات": "allauth.mfa.internal.constants.LoginStageKey.MFA_AUTHENTICATE",
    "أول_أوث_مفا_ينتيرنال_كونستانتس_لوجين_ستاج_مفتاح_MFA_سيجنوب_ويباوثن": "allauth.mfa.internal.constants.LoginStageKey.MFA_SIGNUP_WEBAUTHN",
    "أول_أوث_وتيلس_MAX_وسيرنام_سوفيكس_طول": "allauth.utils.MAX_USERNAME_SUFFIX_LENGTH",
    "أول_أوث_وسيرسيسيونس_ينتيرنال_وسيرسيسيونكيت_TYPE_تشيكينج": "allauth.usersessions.internal.usersessionkit.TYPE_CHECKING",
    "أول_أوث_يدب_ويدك_اب_سيتينجس_TYPE_تشيكينج": "allauth.idp.oidc.app_settings.TYPE_CHECKING",
    "أول_أوث_يدب_ويدك_ينتيرنال_بريفات_مفاتيح_TYPE_تشيكينج": "allauth.idp.oidc.internal.private_keys.TYPE_CHECKING",
    "أول_أوث_يدب_ويدك_ينتيرنال_وثليب_وتيلس_TYPE_تشيكينج": "allauth.idp.oidc.internal.oauthlib.utils.TYPE_CHECKING",
}

IMPORT_MODULES = ['allauth', 'allauth.account.app_settings', 'allauth.account.apps', 'allauth.account.checks', 'allauth.account.migrations.0001_initial', 'allauth.account.migrations.0002_email_max_length', 'allauth.account.migrations.0003_alter_emailaddress_create_unique_verified_email', 'allauth.account.migrations.0004_alter_emailaddress_drop_unique_email', 'allauth.account.migrations.0005_emailaddress_idx_upper_email', 'allauth.account.migrations.0006_emailaddress_lower', 'allauth.account.migrations.0007_emailaddress_idx_email', 'allauth.account.migrations.0008_emailaddress_unique_primary_email_fixup', 'allauth.account.migrations.0009_emailaddress_unique_primary_email', 'allauth.app_settings', 'allauth.core.context', 'allauth.core.exceptions', 'allauth.core.internal.adapter', 'allauth.core.internal.cryptokit', 'allauth.core.internal.datakit', 'allauth.core.internal.deferred', 'allauth.core.internal.jwkkit', 'allauth.core.internal.modelkit', 'allauth.core.internal.ratelimit', 'allauth.core.internal.urlkit', 'allauth.core.ratelimit', 'allauth.decorators', 'allauth.headless.app_settings', 'allauth.headless.apps', 'allauth.headless.checks', 'allauth.headless.tokens.strategies.base', 'allauth.idp.oidc.app_settings', 'allauth.idp.oidc.apps', 'allauth.idp.oidc.internal.oauthlib.utils', 'allauth.idp.oidc.internal.private_keys', 'allauth.idp.oidc.migrations.0002_client_default_scopes', 'allauth.idp.oidc.migrations.0003_client_allow_uri_wildcards', 'allauth.mfa.app_settings', 'allauth.mfa.apps', 'allauth.mfa.checks', 'allauth.mfa.internal.constants', 'allauth.mfa.migrations.0001_initial', 'allauth.mfa.migrations.0002_authenticator_timestamps', 'allauth.mfa.migrations.0003_authenticator_type_uniq', 'allauth.socialaccount.app_settings', 'allauth.socialaccount.apps', 'allauth.socialaccount.checks', 'allauth.socialaccount.migrations.0002_token_max_lengths', 'allauth.socialaccount.migrations.0003_extra_data_default_dict', 'allauth.socialaccount.migrations.0004_app_provider_id_settings', 'allauth.socialaccount.migrations.0005_socialtoken_nullable_app', 'allauth.socialaccount.migrations.0006_alter_socialaccount_extra_data', 'allauth.socialaccount.providers', 'allauth.socialaccount.providers.apple.apple_session', 'allauth.socialaccount.providers.facebook.constants', 'allauth.socialaccount.providers.facebook.forms', 'allauth.socialaccount.providers.facebook.locale', 'allauth.socialaccount.providers.fxa.constants', 'allauth.socialaccount.providers.oauth.oauth1_auth', 'allauth.socialaccount.providers.oauth.urls', 'allauth.socialaccount.providers.oauth2.urls', 'allauth.socialaccount.providers.oauth2.utils', 'allauth.socialaccount.providers.openid.forms', 'allauth.socialaccount.providers.openid.migrations.0001_initial', 'allauth.socialaccount.providers.patreon.constants', 'allauth.socialaccount.providers.snapchat.constants', 'allauth.socialaccount.providers.tiktok.scope', 'allauth.socialaccount.sessions', 'allauth.templatetags.allauth', 'allauth.usersessions.adapter', 'allauth.usersessions.app_settings', 'allauth.usersessions.apps', 'allauth.usersessions.internal.usersessionkit', 'allauth.usersessions.middleware', 'allauth.usersessions.migrations.0001_initial', 'allauth.utils']
IMPORT_CHECK = r"(?<![\w.])(?:allauth)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ALLAUTH_HELP = [
    "# allauth - مصادقة جانغو",
]

_ALLAUTH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _allauth_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ALLAUTH_CONSTS:
        return ALLAUTH_CONSTS[word]
    if word in ALLAUTH_FUNCS:
        return ALLAUTH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ALLAUTH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ALLAUTH_TOKEN.sub(_allauth_replace, text)
