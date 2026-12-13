---
type: "Dataset"
title: "Área Protegida Municipal Reserva Histórica y de Agua Río Yaguarí - GAM Vallegrande"
description: "Información geográfica del Área Protegida Municipal Reserva Histórica y de Agua Río Yaguarí, creada mediante Ley Municipal Nº 22 de fecha 29 de enero de 2018, para proteger y preservar esta fuente histórica de provisión de agua."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmayarioyaguari"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmayarioyaguari)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmayarioyaguari/metadata.json"
    title: "Metadatos de geonode:mmayarioyaguari en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmayarioyaguari/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Protegida Municipal Reserva Histórica y de Agua Río Yaguarí - GAM Vallegrande"
    alt_label:
      - "geonode:mmayarioyaguari"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmayarioyaguari"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmayarioyaguari/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6505
      sha256: "c2dea136a5d4b4d1755ed2d669549e4a78f509c46d6e53651872c3c1807020bc"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmayarioyaguari/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3067
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmayarioyaguari/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17692
      sha256: "2d0b79d9184a78a060ecb144f27964649da331775ab164203601eca2b20df36a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmayarioyaguari/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmayarioyaguari/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmayarioyaguari/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.142105, -18.505388, -64.111498, -18.487354]
---

# Área Protegida Municipal Reserva Histórica y de Agua Río Yaguarí - GAM Vallegrande

Información geográfica del Área Protegida Municipal Reserva Histórica y de Agua Río Yaguarí, creada mediante Ley Municipal Nº 22 de fecha 29 de enero de 2018, para proteger y preservar esta fuente histórica de provisión de agua.

## Ficha técnica

- **Capa original:** `geonode:mmayarioyaguari`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmayarioyaguari`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmayarioyaguari)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-64.142105, -18.505388, -64.111498, -18.487354]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmayarioyaguari/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmayarioyaguari) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmayarioyaguari`).
[^metadata]: Metadatos de geonode:mmayarioyaguari en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmayarioyaguari/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmayarioyaguari/datapackage.json`).
