# مكتبة vcver للغة APL

مكتبة vcver للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `vcver`.

## التثبيت

```
عمار مكتبة تحميل vcver
```

أو من داخل مشروعك:

```apl
استورد vcver
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `vcver`، فلازم تكون متسطبة:

```
pip install vcver
```

## الكلمات اللي بتضيفها

**31 عنصراً عربياً** (الدوال: 18، الثوابت: 13).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فكفير_استثناء_فيرسيونير_خطأ` | `vcver.exception.VersionerError` | دالة |
| `فكفير_سكم_أساس_SCM` | `vcver.scm.base.SCM` | دالة |
| `فكفير_سكم_أساس_SCM_جلب_اسم` | `vcver.scm.base.SCM.get_name` | دالة |
| `فكفير_سكم_أساس_SCM_جلب_بروبيرتيس` | `vcver.scm.base.SCM.get_properties` | دالة |
| `فكفير_سكم_أساس_SCM_هل_ريبو` | `vcver.scm.base.SCM.is_repo` | دالة |
| `فكفير_سكم_أساس_يكستراكت_تاج_فيرسيون` | `vcver.scm.base.extract_tag_version` | دالة |
| `فكفير_سكم_جيت_جيت` | `vcver.scm.git.Git` | دالة |
| `فكفير_سكم_جيت_جيت_جلب_بروبيرتيس` | `vcver.scm.git.Git.get_properties` | دالة |
| `فكفير_سكم_جيت_جيت_جلب_لاتيست_فيرسيون_تاج` | `vcver.scm.git.Git.get_latest_version_tag` | دالة |
| `فكفير_سكم_جيت_جيت_كوماند_خطأ` | `vcver.scm.git.GitCommandError` | دالة |
| `فكفير_سكم_جيت_جيت_هل_ريبو` | `vcver.scm.git.Git.is_repo` | دالة |
| `فكفير_سكم_موك_موك_SCM` | `vcver.scm.mock.MockSCM` | دالة |
| `فكفير_سكم_موك_موك_SCM_جلب_بروبيرتيس` | `vcver.scm.mock.MockSCM.get_properties` | دالة |
| `فكفير_سكم_موك_موك_SCM_هل_ريبو` | `vcver.scm.mock.MockSCM.is_repo` | دالة |
| `فكفير_سيتوب_كيوردس_ينتري_بوينت` | `vcver.setup_keywords_entry_point` | دالة |
| `فكفير_فيرسيون_جلب_فيرسيون` | `vcver.version.get_version` | دالة |
| `فكفير_فيرسيون_ديتيرمين_فيرسيون` | `vcver.version.determine_version` | دالة |
| `فكفير_فيرسيون_نص_ماك_نص_بيب_440_كومباتيبل` | `vcver.version_string.make_string_pep440_compatible` | دالة |
| `فكفير_سكم_أساس_افتراضي_TAG_فيرسيون` | `vcver.scm.base.DEFAULT_TAG_VERSION` | ثابت |
| `فكفير_سكم_جيت_CMD_LIST_TAGS` | `vcver.scm.git.CMD_LIST_TAGS` | ثابت |
| `فكفير_سكم_جيت_CMD_REV_COUNT` | `vcver.scm.git.CMD_REV_COUNT` | ثابت |
| `فكفير_سكم_جيت_CMD_REV_LIST` | `vcver.scm.git.CMD_REV_LIST` | ثابت |
| `فكفير_سكم_جيت_CMD_SHORT_HASH` | `vcver.scm.git.CMD_SHORT_HASH` | ثابت |
| `فكفير_سكم_جيت_CMD_برانتش` | `vcver.scm.git.CMD_BRANCH` | ثابت |
| `فكفير_سكم_جيت_CMD_لاتيست_فيرسيون_TAG` | `vcver.scm.git.CMD_LATEST_VERSION_TAG` | ثابت |
| `فكفير_سكم_جيت_افتراضي_TAG_فيرسيون` | `vcver.scm.git.DEFAULT_TAG_VERSION` | ثابت |
| `فكفير_سكم_جيت_جيت_ريليس_برانتش_REGEX` | `vcver.scm.git.Git.RELEASE_BRANCH_REGEX` | ثابت |
| `فكفير_سكم_موك_موك_SCM_ريليس_برانتش_REGEX` | `vcver.scm.mock.MockSCM.RELEASE_BRANCH_REGEX` | ثابت |
| `فكفير_فيرسيون_افتراضي_TAG_فيرسيون` | `vcver.version.DEFAULT_TAG_VERSION` | ثابت |
| `فكفير_فيرسيون_ريليس_فورمات` | `vcver.version.RELEASE_FORMAT` | ثابت |
| `فكفير_فيرسيون_فورمات` | `vcver.version.FORMAT` | ثابت |
