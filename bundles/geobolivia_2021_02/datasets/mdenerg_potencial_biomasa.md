---
type: "Dataset"
title: "Productividad Anual de Biomasa en Bolivia"
description: "Muestra la Productividad Anual de Biomasa en Bolivia (m3/km2/año), oferta en términos de combustible primario (leña, estiércol, bagazo). Elaborado por Proleña 2010. Información obtenida del Viceministerio de Electricidad y Energías Alternativas VMEEA de fecha 27 de noviembre 2017."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdenerg.Potencial_Biomasa"
    title: "Ítem archivado en Archive.org (geobolivia_mdenerg.Potencial_Biomasa)"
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
      es: "Productividad Anual de Biomasa en Bolivia"
    alt_label:
      - "mdenerg:Potencial_Biomasa"
      - "geobolivia_mdenerg.Potencial_Biomasa"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdenerg.Potencial_Biomasa/mdenerg:Potencial_Biomasa.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 106223
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Productividad Anual de Biomasa en Bolivia

Muestra la Productividad Anual de Biomasa en Bolivia (m3/km2/año), oferta en términos de combustible primario (leña, estiércol, bagazo). Elaborado por Proleña 2010. Información obtenida del Viceministerio de Electricidad y Energías Alternativas VMEEA de fecha 27 de noviembre 2017.

## Ficha técnica

- **Capa original:** `mdenerg:Potencial_Biomasa`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdenerg.Potencial_Biomasa`](https://archive.org/details/geobolivia_mdenerg.Potencial_Biomasa)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdenerg.Potencial_Biomasa) (`https://archive.org/details/geobolivia_mdenerg.Potencial_Biomasa`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
