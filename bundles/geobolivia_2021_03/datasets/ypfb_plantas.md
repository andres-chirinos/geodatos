---
type: "Dataset"
title: "Plantas de Gas y Petróleo YPFB, Bolivia"
description: "Localización de Plantas de Gas y Petróleo, recopiladas de la base de datos histórico del Sistema Catastro Hidrocarburífero del Estado Plurinacional de Bolivia. Esta información proviene de la Infraestructura de Datos Espaciales de Hidrocarburos de Yacimientos Petrolíferos Fiscales Bolivianos - YPFB."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_ypfb.plantas"
    title: "Ítem archivado en Archive.org (geobolivia_ypfb.plantas)"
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
      es: "Plantas de Gas y Petróleo YPFB, Bolivia"
    alt_label:
      - "ypfb:plantas"
      - "geobolivia_ypfb.plantas"
  distributions:
    - ref: "https://archive.org/download/geobolivia_ypfb.plantas/ypfb:plantas.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5108
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Plantas de Gas y Petróleo YPFB, Bolivia

Localización de Plantas de Gas y Petróleo, recopiladas de la base de datos histórico del Sistema Catastro Hidrocarburífero del Estado Plurinacional de Bolivia. Esta información proviene de la Infraestructura de Datos Espaciales de Hidrocarburos de Yacimientos Petrolíferos Fiscales Bolivianos - YPFB.

## Ficha técnica

- **Capa original:** `ypfb:plantas`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_ypfb.plantas`](https://archive.org/details/geobolivia_ypfb.plantas)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_ypfb.plantas) (`https://archive.org/details/geobolivia_ypfb.plantas`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
