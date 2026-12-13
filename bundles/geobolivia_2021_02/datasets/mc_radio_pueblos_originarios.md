---
type: "Dataset"
title: "Radios de los Pueblos Originarios (RPOs), 2015"
description: "Localiza las radios de los Pueblos Originarios, también conocidas como RPO's, componente de la Red Nacional de los Pueblos Indígenas y Originarios a nivel nacional, que corresponden a localidades en las que se registra la implementación de una radio de carácter social o comunitaria. Elaborado por G…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_MC.radio_pueblos_Originarios"
    title: "Ítem archivado en Archive.org (geobolivia_MC.radio_pueblos_Originarios)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv"
    title: "Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv)"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2021-04-28T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Radios de los Pueblos Originarios (RPOs), 2015"
    alt_label:
      - "MC:radio_pueblos_Originarios"
      - "geobolivia_MC.radio_pueblos_Originarios"
  distributions:
    - ref: "https://archive.org/download/geobolivia_MC.radio_pueblos_Originarios/MC:radio_pueblos_Originarios.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 33579
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Radios de los Pueblos Originarios (RPOs), 2015

Localiza las radios de los Pueblos Originarios, también conocidas como RPO's, componente de la Red Nacional de los Pueblos Indígenas y Originarios a nivel nacional, que corresponden a localidades en las que se registra la implementación de una radio de carácter social o comunitaria. Elaborado por GeoBolivia en base a datos de 92 RPO's proporcionadas por el Ministerio de Comunicación en octubre de 2015.

## Ficha técnica

- **Capa original:** `MC:radio_pueblos_Originarios`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_MC.radio_pueblos_Originarios`](https://archive.org/details/geobolivia_MC.radio_pueblos_Originarios)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_MC.radio_pueblos_Originarios) (`https://archive.org/details/geobolivia_MC.radio_pueblos_Originarios`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
