---
type: "Dataset"
title: "Focos avc 0206 2608"
description: "Capa geográfica publicada en el catálogo local de GeoBolivia."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_focos_avc_0206_2608_88e6cddb"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_focos_avc_0206_2608_88e6cddb)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_avc_0206_2608_88e6cddb/metadata.json"
    title: "Metadatos de geonode:focos_avc_0206_2608_88e6cddb en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_avc_0206_2608_88e6cddb/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Focos avc 0206 2608"
    alt_label:
      - "geonode:focos_avc_0206_2608_88e6cddb"
      - "geodatosbolivia_planificacion_geobolivia_geonode_focos_avc_0206_2608_88e6cddb"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_focos_avc_0206_2608_88e6cddb/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15912
      sha256: "1970c0818dfff896c6f4fbd717f0f0b5ddc2ca875d69920ac8fb32c832ca03c3"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_focos_avc_0206_2608_88e6cddb/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 71486
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_focos_avc_0206_2608_88e6cddb/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 37516
      sha256: "939c4e457c4e66737899f6fbd53b65148ac8eadee3b98513e4a0fa14f77e9b51"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_avc_0206_2608_88e6cddb/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_avc_0206_2608_88e6cddb/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_avc_0206_2608_88e6cddb/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.42555, -21.98691, -58.26737, -10.92642]
---

# Focos avc 0206 2608

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:focos_avc_0206_2608_88e6cddb`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_focos_avc_0206_2608_88e6cddb`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_focos_avc_0206_2608_88e6cddb)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 164
- **Extensión WGS84:** `[-69.42555, -21.98691, -58.26737, -10.92642]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_avc_0206_2608_88e6cddb/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_focos_avc_0206_2608_88e6cddb) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_focos_avc_0206_2608_88e6cddb`).
[^metadata]: Metadatos de geonode:focos_avc_0206_2608_88e6cddb en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_avc_0206_2608_88e6cddb/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_avc_0206_2608_88e6cddb/datapackage.json`).
