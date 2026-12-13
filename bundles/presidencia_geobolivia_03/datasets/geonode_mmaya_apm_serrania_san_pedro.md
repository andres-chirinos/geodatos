---
type: "Dataset"
title: "Área Natural Protegida del Cerro de San Pedro - GAM Cercado"
description: "Información geográfica del Área Natural Protegida del Cerro de San Pedro, creado mediante la Ordenanza Municipal 2460/2000 de fecha 07 de enero de 2000. La serranía corresponde a los valles secos interandinos de la Cordillera Oriental de los Andes y resalta una importante diversidad biológica en su…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_serrania_san_pedro"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_serrania_san_pedro)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_serrania_san_pedro/metadata.json"
    title: "Metadatos de geonode:mmaya_apm_serrania_san_pedro en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_serrania_san_pedro/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Natural Protegida del Cerro de San Pedro - GAM Cercado"
    alt_label:
      - "geonode:mmaya_apm_serrania_san_pedro"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_serrania_san_pedro"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_serrania_san_pedro/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5998
      sha256: "1f64c932e3161f4e9edf79ba89b383fe7bb7baf68d7832b859e39a35649439ce"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_serrania_san_pedro/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5665
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_serrania_san_pedro/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18323
      sha256: "3ef1d72dfa6554f3a7babbc8b312de60cee678477160c0d10a20d17e90291fe2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_serrania_san_pedro/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_serrania_san_pedro/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_serrania_san_pedro/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.142394, -17.401795, -66.123344, -17.377698]
---

# Área Natural Protegida del Cerro de San Pedro - GAM Cercado

Información geográfica del Área Natural Protegida del Cerro de San Pedro, creado mediante la Ordenanza Municipal 2460/2000 de fecha 07 de enero de 2000. La serranía corresponde a los valles secos interandinos de la Cordillera Oriental de los Andes y resalta una importante diversidad biológica en su flora y fauna silvestre.

## Ficha técnica

- **Capa original:** `geonode:mmaya_apm_serrania_san_pedro`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_serrania_san_pedro`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_serrania_san_pedro)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-66.142394, -17.401795, -66.123344, -17.377698]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_serrania_san_pedro/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_serrania_san_pedro) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_serrania_san_pedro`).
[^metadata]: Metadatos de geonode:mmaya_apm_serrania_san_pedro en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_serrania_san_pedro/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_serrania_san_pedro/datapackage.json`).
