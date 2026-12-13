---
type: "Dataset"
title: "Serranías de Oruro - GAM Oruro"
description: "Información Geográfica de las Serranía de Oruro, creada a través de la Ley Municipal Nº 004/2013 de fecha 21 de diciembre 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_serraniasdeoruro"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_serraniasdeoruro)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_serraniasdeoruro/metadata.json"
    title: "Metadatos de geonode:mmaya_serraniasdeoruro en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_serraniasdeoruro/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Serranías de Oruro - GAM Oruro"
    alt_label:
      - "geonode:mmaya_serraniasdeoruro"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_serraniasdeoruro"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_serraniasdeoruro/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2969
      sha256: "378576fa6a4365d3cfc09bb7405d4e059f7be8bc8f9f24d52541f592fb65b16f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_serraniasdeoruro/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1442
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_serraniasdeoruro/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17308
      sha256: "5f8b3ac318103a39974c9d5cd1355d7a7736c3933a8bc22b784cb503d932eea7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_serraniasdeoruro/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_serraniasdeoruro/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_serraniasdeoruro/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.133692, -17.978665, -67.11863, -17.964828]
---

# Serranías de Oruro - GAM Oruro

Información Geográfica de las Serranía de Oruro, creada a través de la Ley Municipal Nº 004/2013 de fecha 21 de diciembre 2013.

## Ficha técnica

- **Capa original:** `geonode:mmaya_serraniasdeoruro`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_serraniasdeoruro`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_serraniasdeoruro)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.133692, -17.978665, -67.11863, -17.964828]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_serraniasdeoruro/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_serraniasdeoruro) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_serraniasdeoruro`).
[^metadata]: Metadatos de geonode:mmaya_serraniasdeoruro en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_serraniasdeoruro/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_serraniasdeoruro/datapackage.json`).
