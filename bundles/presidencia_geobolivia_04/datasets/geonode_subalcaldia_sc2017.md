---
type: "Dataset"
title: "Localización de sub alcaldías del municipio de Santa Cruz de la Sierra 2017"
description: "El mapa localiza las quince (15) sub alcaldías del Municipio de Santa Cruz de la Sierra, con sus direcciones y teléfonos, información obtenida de la página web del Concejo Municipal de Santa Cruz de la Sierra, actualizados a julio 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_subalcaldia_sc2017"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_subalcaldia_sc2017)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subalcaldia_sc2017/metadata.json"
    title: "Metadatos de geonode:subalcaldia_sc2017 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subalcaldia_sc2017/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de sub alcaldías del municipio de Santa Cruz de la Sierra 2017"
    alt_label:
      - "geonode:subalcaldia_sc2017"
      - "geodatosbolivia_presidencia_geobolivia_geonode_subalcaldia_sc2017"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_subalcaldia_sc2017/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2358
      sha256: "1d921e04f34c7c4f0dd0b113b6de8d4a4e5374021c1a964cca3d4d1f49ffd3ad"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_subalcaldia_sc2017/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3231
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_subalcaldia_sc2017/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18059
      sha256: "471cea5c56d294f7c5e161dfa1a90e7789ed75f07a99859aac37475772a2cecc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subalcaldia_sc2017/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subalcaldia_sc2017/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subalcaldia_sc2017/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.224865, -17.882308, -62.826743, -17.644411]
---

# Localización de sub alcaldías del municipio de Santa Cruz de la Sierra 2017

El mapa localiza las quince (15) sub alcaldías del Municipio de Santa Cruz de la Sierra, con sus direcciones y teléfonos, información obtenida de la página web del Concejo Municipal de Santa Cruz de la Sierra, actualizados a julio 2017.

## Ficha técnica

- **Capa original:** `geonode:subalcaldia_sc2017`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_subalcaldia_sc2017`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_subalcaldia_sc2017)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 15
- **Extensión WGS84:** `[-63.224865, -17.882308, -62.826743, -17.644411]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subalcaldia_sc2017/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_subalcaldia_sc2017) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_subalcaldia_sc2017`).
[^metadata]: Metadatos de geonode:subalcaldia_sc2017 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subalcaldia_sc2017/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subalcaldia_sc2017/datapackage.json`).
