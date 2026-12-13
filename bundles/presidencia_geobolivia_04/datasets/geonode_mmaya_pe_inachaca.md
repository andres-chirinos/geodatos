---
type: "Dataset"
title: "Área Protegida del Parque Ecológico Incachaca - GAM Colomi"
description: "Información geográfica del Área Protegida del Parque Ecológico Incachaca, creada mediante la Ley Municipal Nº 037/2016 de fecha 16 de marzo de 2016 y modificada a través de la Ley Municipal Autonómica Nº 17/2022 de fecha 03 de agosto de 2022. Categorizada como Parque Ecológico, pertenece a la ecorr…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_pe_inachaca"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_pe_inachaca)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_pe_inachaca/metadata.json"
    title: "Metadatos de geonode:mmaya_pe_inachaca en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_pe_inachaca/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Protegida del Parque Ecológico Incachaca - GAM Colomi"
    alt_label:
      - "geonode:mmaya_pe_inachaca"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_pe_inachaca"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_pe_inachaca/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2316
      sha256: "495317fc10b3cfbefcbf90ebe45bc8a500ec3ee07873589299f8954fb517c8d0"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_pe_inachaca/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 609
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_pe_inachaca/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17064
      sha256: "f5d4a25c950cdc05716829b628f7be0fd732fb7ac397141acac821a2a32c37ea"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_pe_inachaca/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_pe_inachaca/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_pe_inachaca/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.830944, -17.261505, -65.811466, -17.227037]
---

# Área Protegida del Parque Ecológico Incachaca - GAM Colomi

Información geográfica del Área Protegida del Parque Ecológico Incachaca, creada mediante la Ley Municipal Nº 037/2016 de fecha 16 de marzo de 2016 y modificada a través de la Ley Municipal Autonómica Nº 17/2022 de fecha 03 de agosto de 2022. Categorizada como Parque Ecológico, pertenece a la ecorregión puna semi húmeda yungas.

## Ficha técnica

- **Capa original:** `geonode:mmaya_pe_inachaca`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_pe_inachaca`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_pe_inachaca)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.830944, -17.261505, -65.811466, -17.227037]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_pe_inachaca/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_pe_inachaca) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_pe_inachaca`).
[^metadata]: Metadatos de geonode:mmaya_pe_inachaca en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_pe_inachaca/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_pe_inachaca/datapackage.json`).
