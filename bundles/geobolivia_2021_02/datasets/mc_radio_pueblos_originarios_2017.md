---
type: "Dataset"
title: "Radios de los Pueblos Originarios (RPOs), 2017"
description: "Distribución de Radios de los Pueblos Originarios, también conocidas como RPO's, componente de la Red Nacional de los Pueblos Indígenas y Originarios a nivel nacional, que corresponden a localidades en las que se registra la implementación de una radio de carácter social o comunitaria. Elaborado po…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_MC.radio_pueblos_originarios_2017"
    title: "Ítem archivado en Archive.org (geobolivia_MC.radio_pueblos_originarios_2017)"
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
      es: "Radios de los Pueblos Originarios (RPOs), 2017"
    alt_label:
      - "MC:radio_pueblos_originarios_2017"
      - "geobolivia_MC.radio_pueblos_originarios_2017"
  distributions:
    - ref: "https://archive.org/download/geobolivia_MC.radio_pueblos_originarios_2017/MC:radio_pueblos_originarios_2017.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 35622
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Radios de los Pueblos Originarios (RPOs), 2017

Distribución de Radios de los Pueblos Originarios, también conocidas como RPO's, componente de la Red Nacional de los Pueblos Indígenas y Originarios a nivel nacional, que corresponden a localidades en las que se registra la implementación de una radio de carácter social o comunitaria. Elaborado por GeoBolivia en base a datos de 96 RPO's proporcionadas por el Ministerio de Comunicación en agosto de 2017.

## Ficha técnica

- **Capa original:** `MC:radio_pueblos_originarios_2017`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_MC.radio_pueblos_originarios_2017`](https://archive.org/details/geobolivia_MC.radio_pueblos_originarios_2017)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_MC.radio_pueblos_originarios_2017) (`https://archive.org/details/geobolivia_MC.radio_pueblos_originarios_2017`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
