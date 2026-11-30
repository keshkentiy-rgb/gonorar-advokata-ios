# Гонорар адвоката - версія для iPhone та iPad

Оболонка на WKWebView навколо вебверсії калькулятора
(https://advocalc201.netlify.app), тобто та сама конструкція, що й
Android-застосунок: логіка і Методика живуть на сайті, а оновлення
доходять до застосунку без нової збірки.

Розрахована на поширення через **AltStore Classic**, тому збірка
навмисно **без підпису**: AltStore підписує застосунок сам, ключем
Apple ID того, хто встановлює.

## Що всередині

```
project.yml                     опис проєкту для XcodeGen
Sources/AppDelegate.swift       вікно і фірмові кольори
Sources/WebViewController.swift вебпереглядач, офлайн, зовнішні посилання
Sources/OfflineView.swift       екран «Немає зв'язку» з кнопкою повтору
Resources/Info.plist            назва, орієнтація, екран запуску
Resources/Assets.xcassets       іконка 1024 і логотип запуску
altstore/make_source.py         генератор джерела AltStore
.github/workflows/build-ipa.yml збірка .ipa на macOS-раннері GitHub
web/altstore.html               сторінка встановлення для тестувальників
```

Ідентифікатор пакета: `com.keylegalfactors.gonorar`
Мінімальна система: iOS 15.0
Пристрої: iPhone та iPad

## Збірка без Mac

Зібрати iOS-застосунок можна лише на macOS з Xcode. Безкоштовний обхід
для цього і закладено: GitHub дає macOS-раннери, і workflow збирає
`.ipa` там.

1. Створіть на GitHub репозиторій (можна приватний) і завантажте в
   нього вміст цієї теки.
2. Відкрийте вкладку **Actions**, запустіть **Build unsigned IPA**
   (кнопка «Run workflow»), вкажіть версію, наприклад `1.0.0`.
3. Через кілька хвилин у результатах запуску буде артефакт
   `GonorarAdvokata-ipa` з трьома файлами: `GonorarAdvokata.ipa`,
   `source.json`, `icon.png`.

Workflow сам створює реліз `v<версія>` і публікує файли, тому посилання вже
постійні після першого запуску. Якщо хочете запустити збірку з тегу — створіть тег:

```
git tag v1.0.0
git push origin v1.0.0
```

Тоді workflow ще й опублікує реліз, і файли отримають сталі адреси:

```
https://github.com/keshkentiy-rgb/gonorar-advokata-ios/releases/latest/download/GonorarAdvokata.ipa
https://github.com/keshkentiy-rgb/gonorar-advokata-ios/releases/latest/download/source.json
```

Друга адреса і є **джерелом AltStore**, яке дають користувачам.

## Встановлення одним натисканням

Сторінка встановлення (кнопка «Завантажити та встановити»):

```
https://keshkentiy-rgb.github.io/gonorar-advokata-ios/web/altstore.html
```

Пряме посилання, яке відкриває AltStore (використовується на сайті Key
Legal Factors у розділі «Наші застосунки»):

```
altstore://install?url=https%3A%2F%2Fgithub.com%2Fkeshkentiy-rgb%2Fgonorar-advokata-ios%2Freleases%2Flatest%2Fdownload%2FGonorarAdvokata.ipa
```

## Якщо під рукою є Mac

```
brew install xcodegen
xcodegen generate
xcodebuild -project GonorarAdvokata.xcodeproj -scheme GonorarAdvokata \
  -configuration Release -sdk iphoneos -derivedDataPath build \
  CODE_SIGN_IDENTITY="" CODE_SIGNING_REQUIRED=NO CODE_SIGNING_ALLOWED=NO build
mkdir -p Payload && cp -R build/Build/Products/Release-iphoneos/GonorarAdvokata.app Payload/
zip -qry GonorarAdvokata.ipa Payload
```

## Як користувач встановлює застосунок

1. Ставить **AltStore Classic** за інструкцією з altstore.io (потрібен
   комп'ютер з AltServer один раз, далі оновлення по Wi-Fi).
2. У AltStore відкриває **Sources** і додає адресу `source.json`.
3. Встановлює «Гонорар адвоката» зі списку.

## Про що треба знати заздалегідь

AltStore Classic працює без платного акаунта розробника Apple, і за це
доводиться платити зручністю:

- підпис діє **7 днів**, далі застосунок треба оновити через AltStore,
  інакше він перестає запускатись;
- одночасно на пристрої можна тримати **не більше 3** таких застосунків;
- кожен користувач встановлює AltStore і входить своїм Apple ID;
- вбудовані покупки Apple (StoreKit) у такій збірці не працюють, тому
  оплата детального розрахунку на iPhone йде вебспособами, як у браузері,
  а не як через Google Play на Android.

Якщо для ваших колег це завеликий бар'єр, вебверсія на iPhone працює
і без жодного магазину: Safari, кнопка «Поділитися», «На екран
«Додому»». З'являється іконка, застосунок відкривається на весь екран,
нічого не треба оновлювати щотижня.
