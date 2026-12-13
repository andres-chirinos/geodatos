---
type: "Dataset"
title: "Área Protegida Municipal Bosques de Aranjuez - GAM Tarija"
description: "Información geográfica del Área Protegida Municipal Bosques de Aranjuez, creada mediante la Ley Municipal Nº 019 de fecha 14 de enero de 2021."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_bosquearanjuez"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_bosquearanjuez)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_bosquearanjuez/metadata.json"
    title: "Metadatos de geonode:mmaya_bosquearanjuez en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_bosquearanjuez/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Protegida Municipal Bosques de Aranjuez - GAM Tarija"
    alt_label:
      - "geonode:mmaya_bosquearanjuez"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_bosquearanjuez"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_bosquearanjuez/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9128
      sha256: "ce36c01404d76228f61bcc2317cde79308a91fcb82093ff18fb801da3d51c8b0"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_bosquearanjuez/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7718
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_bosquearanjuez/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17899
      sha256: "63ac17fe948343835ca8c758d5ddd49dc3bbf27a8cfebfadc30b923182c83000"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_bosquearanjuez/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_bosquearanjuez/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_bosquearanjuez/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.764407, -21.519837, -64.755008, -21.499211]
---

# Área Protegida Municipal Bosques de Aranjuez - GAM Tarija

Información geográfica del Área Protegida Municipal Bosques de Aranjuez, creada mediante la Ley Municipal Nº 019 de fecha 14 de enero de 2021.

## Ficha técnica

- **Capa original:** `geonode:mmaya_bosquearanjuez`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_bosquearanjuez`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_bosquearanjuez)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-64.764407, -21.519837, -64.755008, -21.499211]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_bosquearanjuez/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_bosquearanjuez) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_bosquearanjuez`).
[^metadata]: Metadatos de geonode:mmaya_bosquearanjuez en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_bosquearanjuez/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_bosquearanjuez/datapackage.json`).
