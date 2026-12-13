---
type: "Dataset"
title: "Focos ap 0206 1308"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_focos_ap_0206_1308_adab3579"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_focos_ap_0206_1308_adab3579)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_ap_0206_1308_adab3579/metadata.json"
    title: "Metadatos de geonode:focos_ap_0206_1308_adab3579 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_ap_0206_1308_adab3579/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Focos ap 0206 1308"
    alt_label:
      - "geonode:focos_ap_0206_1308_adab3579"
      - "geodatosbolivia_planificacion_geobolivia_geonode_focos_ap_0206_1308_adab3579"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_focos_ap_0206_1308_adab3579/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 37168
      sha256: "60093f87bc0b7a3487b111b80d07c22a6563e2a85972730f1cf886be716e0409"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_focos_ap_0206_1308_adab3579/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 271854
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_focos_ap_0206_1308_adab3579/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 45598
      sha256: "ba8a8d684fca752c1a46dc1565d95b5b166d530fe0e5544ae377506da1b92fbb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_ap_0206_1308_adab3579/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_ap_0206_1308_adab3579/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_ap_0206_1308_adab3579/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.06444, -21.98357, -58.27065, -9.84922]
---

# Focos ap 0206 1308

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:focos_ap_0206_1308_adab3579`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_focos_ap_0206_1308_adab3579`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_focos_ap_0206_1308_adab3579)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 599
- **Extensión WGS84:** `[-69.06444, -21.98357, -58.27065, -9.84922]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_ap_0206_1308_adab3579/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_focos_ap_0206_1308_adab3579) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_focos_ap_0206_1308_adab3579`).
[^metadata]: Metadatos de geonode:focos_ap_0206_1308_adab3579 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_ap_0206_1308_adab3579/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_ap_0206_1308_adab3579/datapackage.json`).
