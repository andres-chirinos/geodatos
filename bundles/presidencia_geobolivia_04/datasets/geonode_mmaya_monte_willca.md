---
type: "Dataset"
title: "Área Natural de Manejo Integrado Monte Willca - GAM Sucre"
description: "Información geográfica del Área Natural de Manejo Integrado Monte Willca, creada mediante la Ordenanza Autonómica Municipal Nº 12/12 de fecha 01 de febrero de 2012, ubicado en el municipio de Sucre del departamento de Chuquisaca, categorizada como Área Natural de Manejo Integrado (ANMI) por sus car…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_monte_willca"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_monte_willca)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_monte_willca/metadata.json"
    title: "Metadatos de geonode:mmaya_monte_willca en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_monte_willca/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Natural de Manejo Integrado Monte Willca - GAM Sucre"
    alt_label:
      - "geonode:mmaya_monte_willca"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_monte_willca"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_monte_willca/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 18283
      sha256: "762c4401b4fa9ea9c0e50a502bc3d57e769b1aaaffd4d6101a27ad1f3167e0ff"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_monte_willca/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 41362
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_monte_willca/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25447
      sha256: "b626a5bdf14be12e5b392367d371c142bdaffae20a5dfa4e2d6d5351efe24c09"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_monte_willca/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_monte_willca/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_monte_willca/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.127856, -18.958184, -65.058646, -18.784555]
---

# Área Natural de Manejo Integrado Monte Willca - GAM Sucre

Información geográfica del Área Natural de Manejo Integrado Monte Willca, creada mediante la Ordenanza Autonómica Municipal Nº 12/12 de fecha 01 de febrero de 2012, ubicado en el municipio de Sucre del departamento de Chuquisaca, categorizada como Área Natural de Manejo Integrado (ANMI) por sus características de pulmones naturales, presencia de una gran diversidad de especie nativas de tipo arbóreo, arbustivo, herbáceo, graminoide y de uso silvopastoril y albergar una gran diversidad de flora y fauna silvestre corresponde que sean preservados y protegidos, evitando la tala indiscriminada que no responda a un manojo forestal adecuado.

## Ficha técnica

- **Capa original:** `geonode:mmaya_monte_willca`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_monte_willca`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_monte_willca)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-65.127856, -18.958184, -65.058646, -18.784555]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_monte_willca/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_monte_willca) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_monte_willca`).
[^metadata]: Metadatos de geonode:mmaya_monte_willca en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_monte_willca/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_monte_willca/datapackage.json`).
