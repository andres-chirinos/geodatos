---
type: "Dataset"
title: "Área Natural de Manejo Integrado Quebracho Colorado - GAM Villa Montes"
description: "Información geográfica del Área Natural de Manejo Integrado Quebracho Colorado, creada mediante Ley Municipal Autónoma GAMVM Nº 352, de fecha 14 de marzo de 2022. Ubicada en la jurisdicción del Municipio de Villa Montes, de la Región Autónoma del Gran Chaco del departamento de Tarija."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmayaquebrachocolorado"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmayaquebrachocolorado)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmayaquebrachocolorado/metadata.json"
    title: "Metadatos de geonode:mmayaquebrachocolorado en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmayaquebrachocolorado/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Natural de Manejo Integrado Quebracho Colorado - GAM Villa Montes"
    alt_label:
      - "geonode:mmayaquebrachocolorado"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmayaquebrachocolorado"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmayaquebrachocolorado/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6111
      sha256: "347a92c4bd413d249bb2b5eb3d14046145068cd7203cfb001480422470a15da1"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmayaquebrachocolorado/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1671
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmayaquebrachocolorado/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20126
      sha256: "1ee8ed4c68eff3c2a516b935c94cb286d3c0a8066cf94bc57ff873efa2603102"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmayaquebrachocolorado/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmayaquebrachocolorado/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmayaquebrachocolorado/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-62.667473, -21.317604, -62.294521, -21.108259]
---

# Área Natural de Manejo Integrado Quebracho Colorado - GAM Villa Montes

Información geográfica del Área Natural de Manejo Integrado Quebracho Colorado, creada mediante Ley Municipal Autónoma GAMVM Nº 352, de fecha 14 de marzo de 2022. Ubicada en la jurisdicción del Municipio de Villa Montes, de la Región Autónoma del Gran Chaco del departamento de Tarija.

## Ficha técnica

- **Capa original:** `geonode:mmayaquebrachocolorado`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmayaquebrachocolorado`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmayaquebrachocolorado)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-62.667473, -21.317604, -62.294521, -21.108259]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmayaquebrachocolorado/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmayaquebrachocolorado) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmayaquebrachocolorado`).
[^metadata]: Metadatos de geonode:mmayaquebrachocolorado en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmayaquebrachocolorado/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmayaquebrachocolorado/datapackage.json`).
