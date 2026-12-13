---
type: "Dataset"
title: "Área Protegida Parque Metropolitano de Arocagua - GAM Sacaba"
description: "Información geográfica del Área Protegida Parque Metropolitano de Arocagua, creada mediante la Ley Municipal Nº 025/2014 de fecha 27 de diciembre de 2014. Catergorizada como Parque de Conservación Ecológica; tiene como objetivo conservar las especies de flora y fauna nativas y adaptadas, los recurs…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_pm_tres"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_pm_tres)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_pm_tres/metadata.json"
    title: "Metadatos de geonode:mmaya_pm_tres en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_pm_tres/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Protegida Parque Metropolitano de Arocagua - GAM Sacaba"
    alt_label:
      - "geonode:mmaya_pm_tres"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_pm_tres"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_pm_tres/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4647
      sha256: "0bded34ab7c1506397ecc96380e3d2942b6833c0f62bd1c98bce8696022523a9"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_pm_tres/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4073
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_pm_tres/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18503
      sha256: "6d86e79de0351ae86025dae63147d8d584f0350715c1d1be5b20ab6bd76fccbf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_pm_tres/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_pm_tres/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_pm_tres/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.116942, -17.379315, -66.104287, -17.36011]
---

# Área Protegida Parque Metropolitano de Arocagua - GAM Sacaba

Información geográfica del Área Protegida Parque Metropolitano de Arocagua, creada mediante la Ley Municipal Nº 025/2014 de fecha 27 de diciembre de 2014. Catergorizada como Parque de Conservación Ecológica; tiene como objetivo conservar las especies de flora y fauna nativas y adaptadas, los recursos naturales y los ecosistemas, así como la geomorfología como componentes de la naturaleza, para asegurar el equilibrio en todo el eje metropolitano de Sacaba.

## Ficha técnica

- **Capa original:** `geonode:mmaya_pm_tres`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_pm_tres`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_pm_tres)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-66.116942, -17.379315, -66.104287, -17.36011]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_pm_tres/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_pm_tres) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_pm_tres`).
[^metadata]: Metadatos de geonode:mmaya_pm_tres en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_pm_tres/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_pm_tres/datapackage.json`).
