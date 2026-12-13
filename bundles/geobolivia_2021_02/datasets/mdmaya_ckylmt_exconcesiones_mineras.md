---
type: "Dataset"
title: "Cuenca Katari y Lago Menor del Titicaca - ATE's (ex concesiones mineras), Bolivia"
description: "Muestra las Autorizaciones Transitorias Especiales ATE's (ex concesiones mineras) de tres tipos: Cooperativa (C), Empresa (E) y Particular (P), del área de intervención de la Cuenca, información recopilada del Servicio Técnico de Minas (SETMIN) del 2014. Dato del Viceministerio de Recursos Hídricos…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/mdmaya.CKyLMT_exconcesiones_mineras"
    title: "Ítem archivado en Archive.org (mdmaya.CKyLMT_exconcesiones_mineras)"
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
      es: "Cuenca Katari y Lago Menor del Titicaca - ATE's (ex concesiones mineras), Bolivia"
    alt_label:
      - "mdmaya:CKyLMT_exconcesiones_mineras"
      - "mdmaya.CKyLMT_exconcesiones_mineras"
  distributions:
    - ref: "https://archive.org/download/mdmaya.CKyLMT_exconcesiones_mineras/mdmaya:CKyLMT_exconcesiones_mineras.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 102159
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Cuenca Katari y Lago Menor del Titicaca - ATE's (ex concesiones mineras), Bolivia

Muestra las Autorizaciones Transitorias Especiales ATE's (ex concesiones mineras) de tres tipos: Cooperativa (C), Empresa (E) y Particular (P), del área de intervención de la Cuenca, información recopilada del Servicio Técnico de Minas (SETMIN) del 2014. Dato del Viceministerio de Recursos Hídricos y Riego a noviembre 2017.

## Ficha técnica

- **Capa original:** `mdmaya:CKyLMT_exconcesiones_mineras`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`mdmaya.CKyLMT_exconcesiones_mineras`](https://archive.org/details/mdmaya.CKyLMT_exconcesiones_mineras)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (mdmaya.CKyLMT_exconcesiones_mineras) (`https://archive.org/details/mdmaya.CKyLMT_exconcesiones_mineras`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
