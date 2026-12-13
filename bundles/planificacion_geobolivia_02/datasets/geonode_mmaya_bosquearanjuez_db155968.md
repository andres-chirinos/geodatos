---
type: "Dataset"
title: "Área Protegida Municipal Bosques de Aranjuez - GAM Tarija"
description: "Información geográfica del Área Protegida Municipal Bosques de Aranjuez, creada mediante la Ley Municipal Nº 019 de fecha 14 de enero de 2021."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_bosquearanjuez_db155968"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mmaya_bosquearanjuez_db155968)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_bosquearanjuez_db155968/metadata.json"
    title: "Metadatos de geonode:mmaya_bosquearanjuez_db155968 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_bosquearanjuez_db155968/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Protegida Municipal Bosques de Aranjuez - GAM Tarija"
    alt_label:
      - "geonode:mmaya_bosquearanjuez_db155968"
      - "geodatosbolivia_planificacion_geobolivia_geonode_mmaya_bosquearanjuez_db155968"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_bosquearanjuez_db155968/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8807
      sha256: "57cf05ecd103464fe581bb63028ccb4e4b0a1e507a75127fad7a15b812929479"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_bosquearanjuez_db155968/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7368
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_bosquearanjuez_db155968/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17899
      sha256: "63ac17fe948343835ca8c758d5ddd49dc3bbf27a8cfebfadc30b923182c83000"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_bosquearanjuez_db155968/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_bosquearanjuez_db155968/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_bosquearanjuez_db155968/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.764407, -21.519837, -64.755008, -21.499211]
---

# Área Protegida Municipal Bosques de Aranjuez - GAM Tarija

Información geográfica del Área Protegida Municipal Bosques de Aranjuez, creada mediante la Ley Municipal Nº 019 de fecha 14 de enero de 2021.

## Ficha técnica

- **Capa original:** `geonode:mmaya_bosquearanjuez_db155968`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_mmaya_bosquearanjuez_db155968`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_bosquearanjuez_db155968)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-64.764407, -21.519837, -64.755008, -21.499211]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_bosquearanjuez_db155968/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mmaya_bosquearanjuez_db155968) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_bosquearanjuez_db155968`).
[^metadata]: Metadatos de geonode:mmaya_bosquearanjuez_db155968 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_bosquearanjuez_db155968/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_bosquearanjuez_db155968/datapackage.json`).
