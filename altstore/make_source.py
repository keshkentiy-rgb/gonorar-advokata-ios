#!/usr/bin/env python3
"""Складає JSON-джерело AltStore для застосунку «Гонорар адвоката».

Формат відповідає документації AltStore: у джерелі є назва і масив
застосунків, у кожного застосунку - масив версій. Для AltStore Classic
нотаризація і marketplaceID не потрібні.
"""

import argparse
import json

DESCRIPTION = (
    "Калькулятор погодинного гонорару адвоката за Методикою MCDA 2.0 "
    "Дениса Кешкентія.\n\n"
    "22 критерії, згруповані за п'ятьма напрямами: географія та логістика, "
    "кваліфікація адвоката, характер справи, ресурси та трудомісткість, "
    "процесуальні обставини.\n\n"
    "Окремий модуль рахує витрачений час за Нормативами роботи юриста "
    "з посиланням на пункти Карток, а підсумок показує погодинну ставку, "
    "гонорар за договором і гонорар успіху окремо.\n\n"
    "Розрахунок спирається на статтю 30 Закону України «Про адвокатуру "
    "та адвокатську діяльність»."
)

VERSION_NOTES = (
    "Перша версія для iPhone та iPad. Той самий калькулятор, що й у "
    "вебверсії: 22 критерії Методики 2.0, модуль витраченого часу, "
    "збереження розрахунків і надсилання результату на пошту."
)


def build(args: argparse.Namespace) -> dict:
    icon_url = args.icon or (
        "https://github.com/%s/releases/latest/download/icon.png" % args.repo
        if args.repo else ""
    )

    return {
        "name": "Key Legal Factors",
        "subtitle": "Калькулятор адвокатського гонорару",
        "description": (
            "Застосунки Key Legal Factors B.V. для адвокатів: "
            "розрахунок гонорару за науковою методикою."
        ),
        "website": "https://keylegalfactors.com/",
        "apps": [
            {
                "name": "Гонорар адвоката",
                "bundleIdentifier": "com.keylegalfactors.gonorar",
                "developerName": "Key Legal Factors B.V.",
                "subtitle": "Розрахунок гонорару за Методикою MCDA 2.0",
                "localizedDescription": DESCRIPTION,
                "iconURL": icon_url,
                "category": "business",
                "screenshotURLs": [],
                "appPermissions": {
                    "entitlements": [],
                    "privacy": {},
                },
                "versions": [
                    {
                        "version": args.version,
                        "buildVersion": args.build,
                        "date": args.date,
                        "localizedDescription": VERSION_NOTES,
                        "downloadURL": args.url,
                        "size": int(args.size),
                        "minOSVersion": "15.0",
                    }
                ],
            }
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--version", required=True)
    parser.add_argument("--build", required=True)
    parser.add_argument("--date", required=True)
    parser.add_argument("--size", required=True)
    parser.add_argument("--url", required=True)
    parser.add_argument("--icon", default="")
    parser.add_argument("--repo", default="")
    parser.add_argument("--out", default="source.json")
    args = parser.parse_args()

    with open(args.out, "w", encoding="utf-8") as handle:
        json.dump(build(args), handle, ensure_ascii=False, indent=2)
        handle.write("\n")


if __name__ == "__main__":
    main()
