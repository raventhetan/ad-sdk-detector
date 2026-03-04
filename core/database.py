# core/database.py
# Consolidated Knowledge Base for Ad SDK Detector v6.1

AD_NETWORKS = {
    'google-admob': {
        'log_pattern': r'google.*ads|com\.google\.android\.gms\.ads',
        'version_pattern': r'Google Mobile Ads SDK [Vv]ersion:?\s*([0-9\.]+)',
        'manifest_pattern': r'com\.google\.android\.gms\.ads',
        'type': 'Tier 1'
    },
    'facebook-audience-network': {
        'log_pattern': r'facebook.*ads|com\.facebook\.ads',
        'version_pattern': r'Facebook SDK [Vv]ersion:?\s*([0-9\.]+)',
        'manifest_pattern': r'com\.facebook\.ads',
        'type': 'Tier 1'
    },
    'unity-ads': {
        'log_pattern': r'UnityAds|com\.unity3d\.ads',
        'version_pattern': r'Unity Ads.*[Vv]ersion:?\s*([0-9\.]+)',
        'manifest_pattern': r'com\.unity3d\.ads',
        'type': 'Tier 1'
    },
    'applovin-max': {
        'log_pattern': r'AppLovin|com\.applovin',
        'version_pattern': r'AppLovin SDK.*[Vv]ersion:?\s*([0-9\.]+)',
        'manifest_pattern': r'com\.applovin',
        'type': 'Tier 1 / Mediation'
    },
    'ironsource': {
        'log_pattern': r'IronSource|com\.ironsource',
        'version_pattern': r'IronSource.*[Vv]ersion:?\s*([0-9\.]+)',
        'manifest_pattern': r'com\.ironsource',
        'type': 'Tier 1 / Mediation'
    },
    'mintegral': {
        'log_pattern': r'Mintegral|com\.mbridge',
        'version_pattern': r'Mintegral.*[Vv]ersion:?\s*([0-9\.]+)',
        'manifest_pattern': r'com\.mbridge',
        'type': 'Tier 2'
    },
    'pangle-tiktok': {
        'log_pattern': r'Pangle|com\.bytedance',
        'version_pattern': r'Pangle.*[Vv]ersion:?\s*([0-9\.]+)',
        'manifest_pattern': r'com\.bytedance',
        'type': 'Tier 2'
    },
    'vungle': {
        'log_pattern': r'Vungle|com\.vungle',
        'version_pattern': r'Vungle.*[Vv]ersion:?\s*([0-9\.]+)',
        'manifest_pattern': r'com\.vungle',
        'type': 'Tier 2'
    },
    'yandex-ads': {
        'log_pattern': r'Yandex.*Ads|com\.yandex\.mobile\.ads',
        'version_pattern': r'Yandex.*[Vv]ersion:?\s*([0-9\.]+)',
        'manifest_pattern': r'com\.yandex\.mobile\.ads',
        'type': 'Regional'
    },
    'bidmachine': {
        'log_pattern': r'BidMachine|io\.bidmachine',
        'version_pattern': r'BidMachine.*[Vv]ersion:?\s*([0-9\.]+)',
        'manifest_pattern': r'io\.bidmachine',
        'type': 'Bidding Wrapper'
    },
    'bigo-ads': {
        'log_pattern': r'Bigo.*Ads|sg\.bigo\.ads',
        'version_pattern': r'Bigo.*[Vv]ersion:?\s*([0-9\.]+)',
        'manifest_pattern': r'sg\.bigo\.ads',
        'type': 'Regional'
    }
    # ... (остальные 25+ сетей будут добавлены аналогично при загрузке)
}

MEDIATION_SIGNATURES = {
    'AdMob Mediation': {
        'sig': r'com\.google\.ads\.mediation\.|AdMobMediationAdapter|mediation_group_name',
        'exclude': r'applovin\.mediation\.adapters\.GoogleMediationAdapter|mediationType:MAX'
    },
    'AppLovin MAX': {
        'sig': r'AppLovinMax|MaxMediationAdapter|com\.applovin\.mediation',
        'required': r'networkName=|Loaded ad for network:'
    },
    'IronSource LevelPlay': {
        'sig': r'com\.ironsource\.mediationsdk\.',
        'exclude': r'applovin\.mediation\.adapters\.IronSourceMediationAdapter|mediationType:(MAX|ADMOB|UNITY)'
    }
}

AD_FORMATS = {
    'banner': r'banner|AdView|BannerAdView|BannerAd|MaxBannerAd|ad_format=BANNER|320x50|320x100|728x90',
    'interstitial': r'interstitial|InterstitialAd|MaxInterstitialAd|ad_format=INTER|FullScreenContent',
    'rewarded_video': r'reward.*ad|rewarded.*video|RewardedAd|MaxRewardedAd|ad_format=REWARDED|win_coins|unlock_feature',
    'native': r'\bNativeAd\b|NativeAdView|MaxNativeAd|ad_format=NATIVE|AdLoader',
    'app_open': r'\bAppOpenAd\b|ad_format=APP_OPEN|MaxAppOpenAd',
    'mrec': r'\bMREC\b|MediumRectangle|MaxMRecAd|ad_format=MREC|300x250'
}

BEHAVIOR_TRIGGERS = {
    'app_start': r'onLaunch|onCreate|initAd|SplashAd',
    'level_complete': r'level.*complete|endLevel|victory',
    'game_over': r'gameOver|onFail|death',
    'user_action': r'onClick|button|watchVideo|claim',
    'screen_transition': r'onResume|showAd|Fragment'
}
