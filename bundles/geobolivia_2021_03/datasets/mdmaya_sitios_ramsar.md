---
type: "Dataset"
title: "Localización Sitios Ramsar en Bolivia, 2020"
description: "Muestra la localización de los sitios Ramsar que se hallan en el territorio nacional, un sitio Ramsar es un humedal designado como de importancia internacional bajo la Convención de Ramsar, dato del Ministerio de Medio Ambiente y Agua."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdmaya.Sitios_Ramsar"
    title: "Ítem archivado en Archive.org (geobolivia_mdmaya.Sitios_Ramsar)"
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
      es: "Localización Sitios Ramsar en Bolivia, 2020"
    alt_label:
      - "mdmaya:Sitios_Ramsar"
      - "geobolivia_mdmaya.Sitios_Ramsar"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdmaya.Sitios_Ramsar/mdmaya:Sitios_Ramsar.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 497795
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Localización Sitios Ramsar en Bolivia, 2020

Muestra la localización de los sitios Ramsar que se hallan en el territorio nacional, un sitio Ramsar es un humedal designado como de importancia internacional bajo la Convención de Ramsar, dato del Ministerio de Medio Ambiente y Agua.

## Ficha técnica

- **Capa original:** `mdmaya:Sitios_Ramsar`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdmaya.Sitios_Ramsar`](https://archive.org/details/geobolivia_mdmaya.Sitios_Ramsar)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdmaya.Sitios_Ramsar) (`https://archive.org/details/geobolivia_mdmaya.Sitios_Ramsar`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
