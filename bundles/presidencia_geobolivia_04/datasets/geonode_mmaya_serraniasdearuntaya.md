---
type: "Dataset"
title: "Serranías de Aruntaya - GAM La Paz"
description: "Información geográfica de las Serranías de Aruntaya, creado a través de la Ordenanza Municipal Nº 147/2000 HAM-HCM 117/2000, se declara como patrimonio natural paisajístico del Municipio de La Paz para su conservación y protección."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_serraniasdearuntaya"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_serraniasdearuntaya)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_serraniasdearuntaya/metadata.json"
    title: "Metadatos de geonode:mmaya_serraniasdearuntaya en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_serraniasdearuntaya/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Serranías de Aruntaya - GAM La Paz"
    alt_label:
      - "geonode:mmaya_serraniasdearuntaya"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_serraniasdearuntaya"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_serraniasdearuntaya/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7675
      sha256: "b642ed0792cffd188b81b674e2db029ac72cecc91b1cc4748c63c85195ce27ba"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_serraniasdearuntaya/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8273
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_serraniasdearuntaya/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18480
      sha256: "4136f17eebd6651ea78003721bcb183e3245e8adaf227dc9ef80228673578d1f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_serraniasdearuntaya/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_serraniasdearuntaya/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_serraniasdearuntaya/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.082855, -16.519109, -68.066464, -16.491401]
---

# Serranías de Aruntaya - GAM La Paz

Información geográfica de las Serranías de Aruntaya, creado a través de la Ordenanza Municipal Nº 147/2000 HAM-HCM 117/2000, se declara como patrimonio natural paisajístico del Municipio de La Paz para su conservación y protección.

## Ficha técnica

- **Capa original:** `geonode:mmaya_serraniasdearuntaya`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_serraniasdearuntaya`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_serraniasdearuntaya)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.082855, -16.519109, -68.066464, -16.491401]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_serraniasdearuntaya/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_serraniasdearuntaya) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_serraniasdearuntaya`).
[^metadata]: Metadatos de geonode:mmaya_serraniasdearuntaya en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_serraniasdearuntaya/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_serraniasdearuntaya/datapackage.json`).
