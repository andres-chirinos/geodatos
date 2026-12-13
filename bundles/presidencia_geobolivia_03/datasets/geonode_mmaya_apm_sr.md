---
type: "Dataset"
title: "Área Protegida Municipal Área Natural de Manejo Integrado Pampas del Yacuma - GAM Santa Rosa del Yacuma"
description: "Información geográfica del Área Protegida Municipal Área Natural de Manejo Integrado Pampas del Yacuma, creada a través de la Ordenanza Municipal Nº 15/2007 de 26 de julio de 2007. Plan de Manejo aprobado por la Ley Municipal Nº 09 de 6 de septiembre de 2016. Categorizada como Área Natural de Manej…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_sr"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_sr)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_sr/metadata.json"
    title: "Metadatos de geonode:mmaya_apm_sr en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_sr/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Protegida Municipal Área Natural de Manejo Integrado Pampas del Yacuma - GAM Santa Rosa del Yacuma"
    alt_label:
      - "geonode:mmaya_apm_sr"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_sr"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_sr/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3855
      sha256: "9e979d8a09b976fd0966d5b9428ba46c4f41c73a7ac79a79dd214aa9221d9794"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_sr/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4267
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_sr/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21187
      sha256: "0743db692303e1876f372cf06c197110ec8c80a0b642e994a79a9528539b0c95"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_sr/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_sr/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_sr/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.998078, -14.364805, -66.515876, -13.44091]
---

# Área Protegida Municipal Área Natural de Manejo Integrado Pampas del Yacuma - GAM Santa Rosa del Yacuma

Información geográfica del Área Protegida Municipal Área Natural de Manejo Integrado Pampas del Yacuma, creada a través de la Ordenanza Municipal Nº 15/2007 de 26 de julio de 2007. Plan de Manejo aprobado por la Ley Municipal Nº 09 de 6 de septiembre de 2016. Categorizada como Área Natural de Manejo Integrado.

## Ficha técnica

- **Capa original:** `geonode:mmaya_apm_sr`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_sr`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_sr)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-66.998078, -14.364805, -66.515876, -13.44091]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_sr/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_sr) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_sr`).
[^metadata]: Metadatos de geonode:mmaya_apm_sr en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_sr/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_sr/datapackage.json`).
